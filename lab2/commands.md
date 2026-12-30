# Лабораторна робота 2

## 1. Підготовка середовища

    $ docker --version
    Docker version 29.10.2, build 57d3ebd

    $ docker info
    Client: Docker Engine - Community
     Version:    29.10.2
     Context:    default
     Debug Mode: false
     Plugins:
      buildx: Docker Buildx (Docker Inc.)
        Version:  v0.39.1
        Path:     /usr/libexec/docker/cli-plugins/docker-buildx
      compose: Docker Compose (Docker Inc.)
        Version:  v5.8.1
        Path:     /usr/libexec/docker/cli-plugins/docker-compose
      model: Docker Model Runner (Docker Inc.)
        Version:  v1.2.10
        Path:     /usr/libexec/docker/cli-plugins/docker-model

    Server:
     Containers: 0
      Running: 0
      Paused: 0
      Stopped: 0
     Images: 0
     Server Version: 29.10.2
     Storage Driver: overlayfs
      driver-type: io.containerd.snapshotter.v1
     Logging Driver: json-file
     Cgroup Driver: systemd
     Cgroup Version: 2
     Plugins:
      Volume: local
      Network: bridge host ipvlan macvlan null overlay
      Log: awslogs fluentd gcplogs gelf journald json-file local splunk syslog
     CDI spec directories:
      /etc/cdi
      /var/run/cdi
    ...

## 2. Запуск вебсервера

    $ docker run -d -p 8080:80 --name kamila-webserver nginx:1.30
    Unable to find image 'nginx:1.30' locally
    1.30: Pulling from library/nginx
    6e11f2d9524e: Pull complete
    95e67d9a68c4: Pull complete
    d9a4307b8769: Pull complete
    dd72bb21a14d: Pull complete
    e6322942425e: Pull complete
    b6b5f3edb963: Pull complete
    f6488274c331: Pull complete
    d180f4a0dee2: Download complete
    a301d95984d9: Download complete
    Digest: sha256:3365b0811db5367912f2591c660ec6b4ec3795f3a9e02f675104d1bd25bbb652
    Status: Downloaded newer image for nginx:1.30
    f206b5acb5631107a2e0d1a5e25bd001dfc8a170f6a97402003a6246e3e52c5d

    $ docker ps
    CONTAINER ID   IMAGE        COMMAND                    CREATED                STATUS                PORTS                                         NAMES
    f206b5acb563   nginx:1.30   "/docker-entrypoint.…"     About a minute ago     Up About a minute     0.0.0.0:8080->80/tcp, [::]:8080->80/tcp       kamila-webserver

    $ curl -i http://localhost:8080
    HTTP/1.1 200 OK
    Server: nginx/1.30.9
    Date: Mon, 28 Dec 2026 21:22:52 GMT
    Content-Type: text/html
    Content-Length: 896
    Last-Modified: Thu, 03 Dec 2026 15:17:00 GMT
    Connection: keep-alive
    ETag: "6b1187ec-380"
    Accept-Ranges: bytes

    <!DOCTYPE html>
    <html>
    <head>
    <title>Welcome to nginx!</title>
    <style>
    html { color-scheme: light dark; }
    body { width: 35em; margin: 0 auto;
    font-family: Tahoma, Verdana, Arial, sans-serif; }
    </style>
    </head>
    <body>
    <h1>Welcome to nginx!</h1>
    <p>If you see this page, nginx is successfully installed and working.
    Further configuration is required for the web server, reverse proxy,
    API gateway, load balancer, content cache, or other features.</p>

    <p>For online documentation and support please refer to
    <a href="https://nginx.org/">nginx.org</a>.<br/>
    To engage with the community please visit
    <a href="https://community.nginx.org/">community.nginx.org</a>.<br/>
    For enterprise grade support, professional services, additional
    security features and capabilities please refer to
    <a href="https://f5.com/nginx">f5.com/nginx</a>.</p>
    ...

## 3. Запуск СКБД

    $ docker run -d --name kamila-database -e MYSQL_ROOT_PASSWORD=lab2pass mysql:8.4
    Unable to find image 'mysql:8.4' locally
    8.4: Pulling from library/mysql
    300dc7b9064e: Pull complete
    ce3b48148394: Pull complete
    6ea7a7fdc7dc: Pull complete
    4233bdeaaf75: Pull complete
    78ebdd46f9b9: Pull complete
    014f527ef298: Pull complete
    b4a39ea62a2c: Pull complete
    15fdaecc91d8: Pull complete
    797d4034f708: Pull complete
    926823a4d034: Pull complete
    4a9080091260: Download complete
    19acf65857a4: Download complete
    Digest: sha256:40cbe63f35f4ebcf8261d4bf3eceabce8a7d0043fef38b36315206a0c91a60ea
    Status: Downloaded newer image for mysql:8.4
    d679bde3af93af72721aaf2384b7538d7d61b3ed762d51fa18c3a2813b24b98f

    $ docker ps
    CONTAINER ID   IMAGE        COMMAND                    CREATED                STATUS                PORTS                                         NAMES
    d679bde3af93   mysql:8.4    "docker-entrypoint.s…"     About a minute ago     Up About a minute     3306/tcp, 33060/tcp                           kamila-database
    f206b5acb563   nginx:1.30   "/docker-entrypoint.…"     19 minutes ago         Up 19 minutes         0.0.0.0:8080->80/tcp, [::]:8080->80/tcp       kamila-webserver

    $ docker logs kamila-database
    2026-12-28 21:38:35+00:00 [Note] [Entrypoint]: Entrypoint script for MySQL Server 8.4.13.1-1.el9 started.
    2026-12-28 21:38:45+00:00 [Note] [Entrypoint]: Switching to dedicated user 'mysql'
    2026-12-28 21:38:47+00:00 [Note] [Entrypoint]: Entrypoint script for MySQL Server 8.4.13.1-1.el9 started.
    2026-12-28 21:38:50+00:00 [Note] [Entrypoint]: Initializing database files
    2026-12-28T21:38:50.440973Z 0 [System] [MY-015017] [Server] MySQL Server Initialization - start.
    2026-12-28T21:38:50.446599Z 0 [System] [MY-013169] [Server] /usr/sbin/mysqld (mysqld 8.4.13) initializing of server in progress as process 79
    2026-12-28T21:38:50.446608Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
    2026-12-28T21:38:50.923694Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
    2026-12-28T21:39:07.976688Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
    2026-12-28T21:39:15.717474Z 6 [Warning] [MY-010453] [Server] root@localhost is created with an empty password ! Please consider switching off the --initialize-insecure option.
    2026-12-28T21:39:31.714006Z 0 [System] [MY-015018] [Server] MySQL Server Initialization - end.
    2026-12-28 21:39:31+00:00 [Note] [Entrypoint]: Database files initialized
    2026-12-28 21:39:31+00:00 [Note] [Entrypoint]: Starting temporary server
    2026-12-28T21:39:31.896011Z 0 [System] [MY-015015] [Server] MySQL Server - start.
    2026-12-28T21:39:32.433417Z 0 [System] [MY-010116] [Server] /usr/sbin/mysqld (mysqld 8.4.13) starting as process 118
    2026-12-28T21:39:32.433426Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
    2026-12-28T21:39:32.622947Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
    2026-12-28T21:39:37.391018Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
    2026-12-28T21:39:40.928459Z 0 [Warning] [MY-010068] [Server] CA certificate ca.pem is self signed.
    2026-12-28T21:39:40.932752Z 0 [System] [MY-013602] [Server] Channel mysql_main configured to support TLS. Encrypted connections are now supported for this channel.
    2026-12-28T21:39:40.966052Z 0 [Warning] [MY-011810] [Server] Insecure configuration for --pid-file: Location '/var/run/mysqld' in the path is accessible to all OS users. Consider choosing a different directory.
    2026-12-28T21:39:41.223060Z 0 [System] [MY-011323] [Server] X Plugin ready for connections. Socket: /var/run/mysqld/mysqlx.sock
    2026-12-28T21:39:41.230117Z 0 [System] [MY-010931] [Server] /usr/sbin/mysqld: ready for connections. Version: '8.4.13'  socket: '/var/run/mysqld/mysqld.sock'  port: 0  MySQL Community Server - GPL.
    2026-12-28 21:39:41+00:00 [Note] [Entrypoint]: Temporary server started.
    '/var/lib/mysql/mysql.sock' -> '/var/run/mysqld/mysqld.sock'

    2026-12-28 21:39:53+00:00 [Note] [Entrypoint]: Stopping temporary server
    2026-12-28T21:39:53.940989Z 10 [System] [MY-013172] [Server] Received SHUTDOWN from user root. Shutting down mysqld (Version: 8.4.13).
    2026-12-28T21:39:56.228390Z 0 [System] [MY-010910] [Server] /usr/sbin/mysqld: Shutdown complete (mysqld 8.4.13)  MySQL Community Server - GPL.
    2026-12-28T21:39:56.230941Z 0 [System] [MY-015016] [Server] MySQL Server - end.
    2026-12-28 21:39:56+00:00 [Note] [Entrypoint]: Temporary server stopped

    2026-12-28 21:39:56+00:00 [Note] [Entrypoint]: MySQL init process done. Ready for start up.

    2026-12-28T21:39:57.062113Z 0 [System] [MY-015015] [Server] MySQL Server - start.
    2026-12-28T21:39:58.432418Z 0 [System] [MY-010116] [Server] /usr/sbin/mysqld (mysqld 8.4.13) starting as process 1
    2026-12-28T21:39:58.432429Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
    2026-12-28T21:39:58.467990Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
    2026-12-28T21:40:01.996420Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
    2026-12-28T21:40:03.818281Z 0 [Warning] [MY-010068] [Server] CA certificate ca.pem is self signed.
    2026-12-28T21:40:03.818355Z 0 [System] [MY-013602] [Server] Channel mysql_main configured to support TLS. Encrypted connections are now supported for this channel.
    2026-12-28T21:40:03.858919Z 0 [Warning] [MY-011810] [Server] Insecure configuration for --pid-file: Location '/var/run/mysqld' in the path is accessible to all OS users. Consider choosing a different directory.
    2026-12-28T21:40:04.177548Z 0 [System] [MY-010931] [Server] /usr/sbin/mysqld: ready for connections. Version: '8.4.13'  socket: '/var/run/mysqld/mysqld.sock'  port: 3306  MySQL Community Server - GPL.
    2026-12-28T21:40:04.178978Z 0 [System] [MY-011323] [Server] X Plugin ready for connections. Bind-address: '::' port: 33060, socket: /var/run/mysqld/mysqlx.sock

## 4. Інтерактивний контейнер операційної системи

    $ docker run -it --name kamila-os fedora:43 /bin/bash
    Unable to find image 'fedora:43' locally
    43: Pulling from library/fedora
    0b29077730bf: Pull complete
    fb5e3cb2f7da: Download complete
    c0b9baabc358: Download complete
    Digest: sha256:f01112b9a1f1d0504ad962d9adfa401425033f8ab067e0a821904ebdde5b8ca5
    Status: Downloaded newer image for fedora:43

    $ ls /
    afs  bin  boot  dev  etc  home  lib  lib64  media  mnt  opt  proc  root  run  sbin  srv  sys  tmp  usr  var

    $ cat /etc/os-release
    NAME="Fedora Linux"
    VERSION="43 (Container Image)"
    RELEASE_TYPE=stable
    ID=fedora
    VERSION_ID=43
    VERSION_CODENAME=""
    PRETTY_NAME="Fedora Linux 43 (Container Image)"
    ANSI_COLOR="0;38;2;60;110;180"
    LOGO=fedora-logo-icon
    CPE_NAME="cpe:/o:fedoraproject:fedora:43"
    DEFAULT_HOSTNAME="fedora"
    HOME_URL="https://fedoraproject.org/"
    DOCUMENTATION_URL="https://docs.fedoraproject.org/en-US/fedora/f43/"
    SUPPORT_URL="https://ask.fedoraproject.org/"
    BUG_REPORT_URL="https://bugzilla.redhat.com/"
    REDHAT_BUGZILLA_PRODUCT="Fedora"
    REDHAT_BUGZILLA_PRODUCT_VERSION=43
    REDHAT_SUPPORT_PRODUCT="Fedora"
    REDHAT_SUPPORT_PRODUCT_VERSION=43
    SUPPORT_END=2026-12-02
    VARIANT="Container Image"
    VARIANT_ID=container

    $ exit
    exit

## 5. Фоновий контейнер і docker exec

    $ docker run -d --name kamila-os-d fedora:43 sleep infinity
    9614c5fda463a00083da735342c9713475c6eb3fd288cbce6973a0f5ac712d23

    $ docker exec -it kamila-os-d /bin/bash
    [root@9614c5fda463 /]# ls /
    afs  bin  boot  dev  etc  home  lib  lib64  media  mnt  opt  proc  root  run  sbin  srv  sys  tmp  usr  var

    $ exit
    exit

    $ docker ps
    CONTAINER ID   IMAGE        COMMAND                    CREATED                STATUS                PORTS                                         NAMES
    9614c5fda463   fedora:43    "sleep infinity"           42 seconds ago         Up 41 seconds                                                       kamila-os-d
    d679bde3af93   mysql:8.4    "docker-entrypoint.s…"     8 minutes ago          Up 8 minutes          3306/tcp, 33060/tcp                           kamila-database
    f206b5acb563   nginx:1.30   "/docker-entrypoint.…"     26 minutes ago         Up 26 minutes         0.0.0.0:8080->80/tcp, [::]:8080->80/tcp       kamila-webserver

    $ docker ps -a
    CONTAINER ID   IMAGE        COMMAND                    CREATED                STATUS                      PORTS                                         NAMES
    9614c5fda463   fedora:43    "sleep infinity"           57 seconds ago         Up 56 seconds                                                             kamila-os-d
    1f1e1979ada3   fedora:43    "/bin/bash"                3 minutes ago          Exited (0) 2 minutes ago                                                  kamila-os
    d679bde3af93   mysql:8.4    "docker-entrypoint.s…"     8 minutes ago          Up 8 minutes                3306/tcp, 33060/tcp                           kamila-database
    f206b5acb563   nginx:1.30   "/docker-entrypoint.…"     26 minutes ago         Up 26 minutes               0.0.0.0:8080->80/tcp, [::]:8080->80/tcp       kamila-webserver

## 6. Дослідження контейнера

    $ docker inspect kamila-webserver
    [
        {
            "Id": "f206b5acb5631107a2e0d1a5e25bd001dfc8a170f6a97402003a6246e3e52c5d",
            "Created": "2026-12-28T21:21:01.034968535Z",
            "Path": "/docker-entrypoint.sh",
            "Args": [
                "nginx",
                "-g",
                "daemon off;"
            ],
            "State": {
                "Status": "running",
                "Running": true,
                "Paused": false,
                "Restarting": false,
                "OOMKilled": false,
                "Dead": false,
                "Pid": 3739,
                "ExitCode": 0,
                "Error": "",
                "StartedAt": "2026-12-28T21:21:03.439248308Z",
                "FinishedAt": "0001-01-01T00:00:00Z"
            },
            "Image": "sha256:3365b0811db5367912f2591c660ec6b4ec3795f3a9e02f675104d1bd25bbb652",
            "ResolvConfPath": "/var/lib/docker/containers/f206b5acb5631107a2e0d1a5e25bd001dfc8a170f6a97402003a6246e3e52c5d/resolv.conf",
            "HostnamePath": "/var/lib/docker/containers/f206b5acb5631107a2e0d1a5e25bd001dfc8a170f6a97402003a6246e3e52c5d/hostname",
            "HostsPath": "/var/lib/docker/containers/f206b5acb5631107a2e0d1a5e25bd001dfc8a170f6a97402003a6246e3e52c5d/hosts",
            "LogPath": "/var/lib/docker/containers/f206b5acb5631107a2e0d1a5e25bd001dfc8a170f6a97402003a6246e3e52c5d/f206b5acb5631107a2e0d1a5e25bd001dfc8a170f6a97402003a6246e3e52c5d-json.log",
            "Name": "/kamila-webserver",
            "RestartCount": 0,
            "Driver": "overlayfs",
            "Platform": "linux",
            "MountLabel": "",
            "ProcessLabel": "",
            "AppArmorProfile": "docker-default",
    ...

    $ docker inspect --format '{{.State.Status}} {{.Config.Image}}' kamila-webserver
    running nginx:1.30

    $ docker images
    IMAGE        ID               DISK USAGE    CONTENT SIZE     EXTRA
    fedora:43    f01112b9a1f1     272MB         70.9MB           U
    mysql:8.4    40cbe63f35f4     1.1GB         247MB            U
    nginx:1.30   3365b0811db5     243MB         66.6MB           U

## 7. Завершення роботи з ресурсами

    $ docker stop kamila-webserver
    kamila-webserver

    $ docker rm kamila-webserver
    kamila-webserver

    $ docker stop kamila-database kamila-os-d
    kamila-database
    kamila-os-d

    $ docker rm kamila-database kamila-os kamila-os-d
    kamila-database
    kamila-os
    kamila-os-d

    $ docker ps -a
    CONTAINER ID   IMAGE   COMMAND   CREATED   STATUS   PORTS     NAMES

    $ docker rmi nginx:1.30 mysql:8.4 fedora:43
    Untagged: nginx:1.30
    Deleted: sha256:3365b0811db5367912f2591c660ec6b4ec3795f3a9e02f675104d1bd25bbb652
    Untagged: mysql:8.4
    Deleted: sha256:40cbe63f35f4ebcf8261d4bf3eceabce8a7d0043fef38b36315206a0c91a60ea
    Untagged: fedora:43
    Deleted: sha256:f01112b9a1f1d0504ad962d9adfa401425033f8ab067e0a821904ebdde5b8ca5

    $ docker images
    IMAGE        ID               DISK USAGE    CONTENT SIZE     EXTRA
