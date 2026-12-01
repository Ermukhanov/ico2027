FROM golang:1.22-alpine AS build

WORKDIR /app
COPY go.mod ./
RUN go mod download
COPY . .
RUN CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -o /foodious ./main.go

FROM alpine:3.20
RUN adduser -D -u 1000 ctf
WORKDIR /home/ctf

COPY --from=build /foodious /home/ctf/foodious
COPY data /home/ctf/data
COPY flag.txt /home/ctf/flag.txt
COPY static /home/ctf/static

EXPOSE 8080
USER ctf
ENTRYPOINT ["/home/ctf/foodious"]
