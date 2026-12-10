# Go S3 Streaming & Asynq Workers

## 1. S3 (`internal/storage/s3.go`)

Stream from `io.Reader` (e.g., `r.Body`) so full uploads never buffer in RAM. Use IAM roles in prod; env credentials locally.

```go
package storage

import (
    "context"
    "fmt"
    "io"

    "github.com/aws/aws-sdk-go-v2/aws"
    "github.com/aws/aws-sdk-go-v2/config"
    "github.com/aws/aws-sdk-go-v2/service/s3"
)

type S3Client struct {
    client *s3.Client
    bucket string
    region string
}

func NewS3Client(ctx context.Context, bucket, region string) (*S3Client, error) {
    cfg, err := config.LoadDefaultConfig(ctx, config.WithRegion(region))
    if err != nil {
        return nil, fmt.Errorf("load aws config: %w", err)
    }
    return &S3Client{client: s3.NewFromConfig(cfg), bucket: bucket, region: region}, nil
}

func (s *S3Client) Upload(ctx context.Context, key, contentType string, body io.Reader) (string, error) {
    _, err := s.client.PutObject(ctx, &s3.PutObjectInput{
        Bucket:      aws.String(s.bucket),
        Key:         aws.String(key),
        Body:        body,
        ContentType: aws.String(contentType),
    })
    if err != nil {
        return "", fmt.Errorf("s3 upload %s: %w", key, err)
    }
    return fmt.Sprintf("https://%s.s3.%s.amazonaws.com/%s", s.bucket, s.region, key), nil
}

func (s *S3Client) Download(ctx context.Context, key string) (io.ReadCloser, error) {
    out, err := s.client.GetObject(ctx, &s3.GetObjectInput{
        Bucket: aws.String(s.bucket),
        Key:    aws.String(key),
    })
    if err != nil {
        return nil, fmt.Errorf("s3 download %s: %w", key, err)
    }
    return out.Body, nil // caller MUST close
}
```

For large files, use `github.com/aws/aws-sdk-go-v2/feature/s3/manager` (`manager.NewUploader(s.client)`).

## 2. Asynq background jobs (`internal/jobs/tasks.go`)

```go
// go get github.com/hibiken/asynq
package jobs

const TaskProcessImage = "image:process"

type ProcessImagePayload struct {
    AssetID      string `json:"asset_id"`
    S3Key        string `json:"s3_key"`
    Mode         string `json:"mode"`          // "compress" | "original" | "resize"
    TargetFormat string `json:"target_format"` // "webp" | "jpeg"
}

func EnqueueProcessImage(client *asynq.Client, p ProcessImagePayload) error {
    payload, err := json.Marshal(p)
    if err != nil {
        return fmt.Errorf("marshal payload: %w", err)
    }
    task := asynq.NewTask(TaskProcessImage, payload,
        asynq.MaxRetry(3),
        asynq.Timeout(5*time.Minute),
    )
    _, err = client.Enqueue(task, asynq.Queue("media"))
    return err
}

func NewWorkerServer(redisOpt asynq.RedisClientOpt, queries *db.Queries, s3 *storage.S3Client) *asynq.Server {
    srv := asynq.NewServer(redisOpt, asynq.Config{
        Concurrency: 10,
        Queues:      map[string]int{"media": 6, "default": 3, "low": 1},
    })
    mux := asynq.NewServeMux()
    mux.HandleFunc(TaskProcessImage, handleProcessImage(queries, s3))
    go func() {
        if err := srv.Run(mux); err != nil {
            log.Fatalf("asynq server error: %v", err)
        }
    }()
    return srv
}

func handleProcessImage(q *db.Queries, s3 *storage.S3Client) asynq.HandlerFunc {
    return func(ctx context.Context, t *asynq.Task) error {
        var p ProcessImagePayload
        if err := json.Unmarshal(t.Payload(), &p); err != nil {
            return fmt.Errorf("unmarshal: %w", err)
        }
        body, err := s3.Download(ctx, p.S3Key)
        if err != nil {
            return err
        }
        defer body.Close()
        return nil
    }
}
```
