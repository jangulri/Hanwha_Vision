/*
 * talk.c — central <-> client 1:1 채팅 프로그램
 *
 *   키보드 입력(내가 치는 것)과 상대방 메시지(들어오는 것)를 '동시에'
 *   처리해야 하므로 fork()로 프로세스를 둘로 나눈다.
 *     - 부모 프로세스: 키보드(stdin) -> 소켓으로 전송 (send)
 *     - 자식 프로세스: 소켓 -> 화면(stdout)으로 출력 (recv)
 *   자식의 PPID 는 부모의 PID 와 같다 (fork 로 만들었으므로).
 *
 * 사용법:
 *   서버 쪽(central): ./talk server <port>
 *   접속 쪽(client) : ./talk connect <상대IP> <port>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <signal.h>
#include <arpa/inet.h>
#include <sys/socket.h>
#include <sys/wait.h>

static void die(const char *msg) { perror(msg); exit(1); }

/* 연결된 소켓 하나를 얻는다 (서버/클라 공통) */
static int make_connection(int argc, char **argv) {
    int sock;
    struct sockaddr_in addr;
    memset(&addr, 0, sizeof addr);
    addr.sin_family = AF_INET;

    if (strcmp(argv[1], "server") == 0) {
        /* 서버: listen 후 상대가 접속해 오기를 기다린다 */
        int port = atoi(argv[2]);
        int lsock = socket(AF_INET, SOCK_STREAM, 0);
        if (lsock < 0) die("socket");
        int yes = 1;
        setsockopt(lsock, SOL_SOCKET, SO_REUSEADDR, &yes, sizeof yes);
        addr.sin_addr.s_addr = INADDR_ANY;
        addr.sin_port = htons(port);
        if (bind(lsock, (struct sockaddr *)&addr, sizeof addr) < 0) die("bind");
        if (listen(lsock, 1) < 0) die("listen");
        printf("[대기] 포트 %d 에서 상대 접속을 기다립니다...\n", port);
        fflush(stdout);
        sock = accept(lsock, NULL, NULL);
        if (sock < 0) die("accept");
        close(lsock);
        printf("[연결됨] 상대가 접속했습니다. 채팅을 시작하세요.\n");
        fflush(stdout);
    } else if (strcmp(argv[1], "connect") == 0) {
        /* 클라이언트: 서버에 접속한다 */
        int port = atoi(argv[3]);
        sock = socket(AF_INET, SOCK_STREAM, 0);
        if (sock < 0) die("socket");
        addr.sin_port = htons(port);
        if (inet_pton(AF_INET, argv[2], &addr.sin_addr) <= 0) die("inet_pton");
        if (connect(sock, (struct sockaddr *)&addr, sizeof addr) < 0) die("connect");
        printf("[연결됨] %s:%d 에 접속했습니다. 채팅을 시작하세요.\n", argv[2], port);
        fflush(stdout);
    } else {
        fprintf(stderr, "사용법:\n  서버: %s server <port>\n  접속: %s connect <IP> <port>\n",
                argv[0], argv[0]);
        exit(1);
    }
    return sock;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "사용법:\n  서버: %s server <port>\n  접속: %s connect <IP> <port>\n",
                argv[0], argv[0]);
        return 1;
    }

    int sock = make_connection(argc, argv);

    /* 여기서 프로세스를 둘로 나눈다 */
    pid_t pid = fork();
    if (pid < 0) die("fork");

    if (pid > 0) {
        /* ---- 부모: 키보드 입력 -> 소켓 전송 ---- */
        char buf[1024];
        while (fgets(buf, sizeof buf, stdin) != NULL) {
            if (send(sock, buf, strlen(buf), 0) <= 0) break;
        }
        /* 내가 끝내면(EOF) 자식도 정리하고 소켓을 닫는다 */
        kill(pid, SIGTERM);
        shutdown(sock, SHUT_RDWR);
        close(sock);
        waitpid(pid, NULL, 0);
        printf("\n[종료] 채팅을 마칩니다.\n");
    } else {
        /* ---- 자식: 소켓 수신 -> 화면 출력 ---- */
        char buf[1024];
        ssize_t n;
        while ((n = recv(sock, buf, sizeof buf - 1, 0)) > 0) {
            buf[n] = '\0';
            printf("[상대] %s", buf);
            fflush(stdout);
        }
        /* 상대가 연결을 끊으면 부모(키보드 대기 중)도 깨워 종료시킨다 */
        printf("\n[알림] 상대가 연결을 종료했습니다. Enter 를 누르세요.\n");
        fflush(stdout);
        kill(getppid(), SIGTERM);
    }
    return 0;
}
