# Simple LocalDemo for Apache Kafka

1. Show docker compose code
2. Show producer & consumer code

3. Demo

In one terminal
```
docker compose up -d --build
docker compose logs -f
```

In another terminal
```
curl -X POST "http://localhost:8000/send?message=HelloKafka"
curl -X POST "http://localhost:8000/send?message=HelloAgain"

docker compose stop consumer
curl -X POST "http://localhost:8000/send?message=Hello1"
curl -X POST "http://localhost:8000/send?message=Hello2"
docker compose start consumer
```

