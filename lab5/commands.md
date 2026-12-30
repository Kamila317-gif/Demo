# Лабораторна робота № 5 - Docker Networking

## 1. Підготовка середовища

Команда:

    docker --version

Вивід:

    Docker version 29.10.2, build 57d3ebd

Команда:

    docker info

Вивід:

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
     Swarm: inactive
     Runtimes: io.containerd.runc.v2 runc
     Default Runtime: runc
     Init Binary: docker-init
     containerd version: 4c315d1b6e22360ebab31214e9e4302f503988df
     runc version: v1.5.3-0-g46365c62
     init version: de40ad0
     Security Options:
      apparmor
       Profile: default
      seccomp
       Profile: builtin
      cgroupns
     Kernel Version: 7.3.0-23-generic
     Operating System: Ubuntu 26.10
     OSType: linux
     Architecture: x86_64
     CPUs: 2
     Total Memory: 3.818GiB
     Name: kamila-dev
     ID: 675addcd-9ea9-42e3-94c3-928b178d2ff4
     Docker Root Dir: /var/lib/docker
     Debug Mode: false
     Experimental: false
     Insecure Registries:
      127.0.0.0/8
      ::1/128
     Live Restore Enabled: false
     Firewall Backend: iptables
      EnableUserlandProxy: true
      UserlandProxyPath: /usr/bin/docker-proxy

Команда:

    ss -ltn '( sport = :8080 or sport = :5432 )'

Вивід:

    State    Recv-Q    Send-Q    Local Address:Port    Peer Address:Port

## 2. Підготовка застосунку та даних

Команда:

    tree

Вивід:

    .
    ├── app.py
    ├── commands.md
    ├── Dockerfile
    ├── requirements.txt
    └── sql
        ├── mysql.sql
        └── postgres.sql

    2 directories, 6 files

Команда:

    tree -a

Вивід:

    .
    ├── app.py
    ├── commands.md
    ├── Dockerfile
    ├── .dockerignore
    ├── .gitignore
    ├── requirements.txt
    └── sql
        ├── mysql.sql
        └── postgres.sql

    2 directories, 8 files

## 3. Архітектура 1. Мережі та MySQL

Команда:

    docker network inspect $(docker network ls -q) --format '{{.Name}} {{json .IPAM.Config}}'

Вивід:

    bridge [{"Subnet":"172.17.0.0/16","Gateway":"172.17.0.1"}]
    host null
    none null

Команда:

    ip -4 route

Вивід:

    default via 10.0.2.2 dev enp0s3 proto dhcp src 10.0.2.15 metric 100
    10.0.2.0/24 dev enp0s3 proto kernel scope link src 10.0.2.15 metric 100
    172.17.0.0/16 dev docker0 proto kernel scope link src 172.17.0.1 linkdown

Команда:

    export LAB_PREFIX="lab5-kamila"

Вивід: немає.

Команда:

    docker network create --driver bridge \
      --subnet "172.28.${JOURNAL_NO}.0/24" \
      --gateway "172.28.${JOURNAL_NO}.1" \
      "public-net-${LAB_PREFIX}"

Вивід:

    ebb8acbdfab2b4b1fa472888341b585bc0c459885b4245ac26340f1e13d738f3

Команда:

    docker network create --driver bridge --internal \
      --subnet "172.29.${JOURNAL_NO}.0/24" \
      --gateway "172.29.${JOURNAL_NO}.1" \
      "private-net-${LAB_PREFIX}"

Вивід:

    34f7de14a265304caf35a4589e148ac8027d793c8eee9d7f5548fac7208b8a8c

Команда:

    docker volume create "${LAB_PREFIX}-mysql-data"

Вивід:

    lab5-kamila-mysql-data

Команда:

    docker run -d --name "${LAB_PREFIX}-mysql" \
      --network "private-net-${LAB_PREFIX}" --network-alias mysql_db \
      --env-file mysql.env \
      -v "${LAB_PREFIX}-mysql-data:/var/lib/mysql" \
      mysql:8.4

Вивід:

    Unable to find image 'mysql:8.4' locally
    8.4: Pulling from library/mysql
    300dc7b9064e: Pull complete
    ce3b48148394: Pull complete
    b4a39ea62a2c: Pull complete
    6ea7a7fdc7dc: Pull complete
    15fdaecc91d8: Pull complete
    797d4034f708: Pull complete
    926823a4d034: Pull complete
    4233bdeaaf75: Pull complete
    78ebdd46f9b9: Pull complete
    014f527ef298: Pull complete
    4a9080091260: Download complete
    19acf65857a4: Download complete
    Digest: sha256:40cbe63f35f4ebcf8261d4bf3eceabce8a7d0043fef38b36315206a0c91a60ea
    Status: Downloaded newer image for mysql:8.4
    5f4ddabcc863ee17bb67994305fd1d7e0c1a092721daecc99e10b5b7ca0a9ab6

Команда:

    docker logs --tail 60 "${LAB_PREFIX}-mysql"

Вивід:

    2026-12-29 07:13:35+00:00 [Note] [Entrypoint]: Entrypoint script for MySQL Server 8.4.13.1-1.el9 started.
    2026-12-29 07:13:38+00:00 [Note] [Entrypoint]: Switching to dedicated user 'mysql'
    2026-12-29 07:13:38+00:00 [Note] [Entrypoint]: Entrypoint script for MySQL Server 8.4.13.1-1.el9 started.
    2026-12-29 07:13:39+00:00 [Note] [Entrypoint]: Initializing database files
    2026-12-29T07:13:39.710350Z 0 [System] [MY-015017] [Server] MySQL Server Initialization - start.
    2026-12-29T07:13:39.714392Z 0 [System] [MY-013169] [Server] /usr/sbin/mysqld (mysqld 8.4.13) initializing of server in progress as process 78
    2026-12-29T07:13:39.714400Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
    2026-12-29T07:13:39.862327Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
    2026-12-29T07:13:43.530797Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
    2026-12-29T07:13:51.560107Z 6 [Warning] [MY-010453] [Server] root@localhost is created with an empty password ! Please consider switching off the --initialize-insecure option.
    2026-12-29T07:14:02.223282Z 0 [System] [MY-015018] [Server] MySQL Server Initialization - end.
    2026-12-29 07:14:02+00:00 [Note] [Entrypoint]: Database files initialized
    2026-12-29 07:14:02+00:00 [Note] [Entrypoint]: Starting temporary server
    2026-12-29T07:14:02.665799Z 0 [System] [MY-015015] [Server] MySQL Server - start.
    2026-12-29T07:14:04.439364Z 0 [System] [MY-010116] [Server] /usr/sbin/mysqld (mysqld 8.4.13) starting as process 117
    2026-12-29T07:14:04.439374Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
    2026-12-29T07:14:04.603976Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
    2026-12-29T07:14:13.446469Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
    2026-12-29T07:14:16.582423Z 0 [Warning] [MY-010068] [Server] CA certificate ca.pem is self signed.
    2026-12-29T07:14:16.583303Z 0 [System] [MY-013602] [Server] Channel mysql_main configured to support TLS. Encrypted connections are now supported for this channel.
    2026-12-29T07:14:16.602042Z 0 [Warning] [MY-011810] [Server] Insecure configuration for --pid-file: Location '/var/run/mysqld' in the path is accessible to all OS users. Consider choosing a different directory.
    2026-12-29T07:14:16.833549Z 0 [System] [MY-010931] [Server] /usr/sbin/mysqld: ready for connections. Version: '8.4.13'  socket: '/var/run/mysqld/mysqld.sock'  port: 0  MySQL Community Server - GPL.
    2026-12-29T07:14:16.833548Z 0 [System] [MY-011323] [Server] X Plugin ready for connections. Socket: /var/run/mysqld/mysqlx.sock
    2026-12-29 07:14:17+00:00 [Note] [Entrypoint]: Temporary server started.
    '/var/lib/mysql/mysql.sock' -> '/var/run/mysqld/mysqld.sock'
    2026-12-29 07:14:35+00:00 [Note] [Entrypoint]: Creating database lab5
    2026-12-29 07:14:35+00:00 [Note] [Entrypoint]: Creating user lab5
    2026-12-29 07:14:36+00:00 [Note] [Entrypoint]: Giving user lab5 access to schema lab5

    2026-12-29 07:14:36+00:00 [Note] [Entrypoint]: Stopping temporary server
    2026-12-29T07:14:36.660923Z 13 [System] [MY-013172] [Server] Received SHUTDOWN from user root. Shutting down mysqld (Version: 8.4.13).
    2026-12-29T07:14:39.045629Z 0 [System] [MY-010910] [Server] /usr/sbin/mysqld: Shutdown complete (mysqld 8.4.13)  MySQL Community Server - GPL.
    2026-12-29T07:14:39.046126Z 0 [System] [MY-015016] [Server] MySQL Server - end.
    2026-12-29 07:14:39+00:00 [Note] [Entrypoint]: Temporary server stopped

    2026-12-29 07:14:39+00:00 [Note] [Entrypoint]: MySQL init process done. Ready for start up.

    2026-12-29T07:14:40.075947Z 0 [System] [MY-015015] [Server] MySQL Server - start.
    2026-12-29T07:14:41.681808Z 0 [System] [MY-010116] [Server] /usr/sbin/mysqld (mysqld 8.4.13) starting as process 1
    2026-12-29T07:14:41.681832Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
    2026-12-29T07:14:42.084229Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
    2026-12-29T07:15:01.198243Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
    2026-12-29T07:15:03.402385Z 0 [Warning] [MY-010068] [Server] CA certificate ca.pem is self signed.
    2026-12-29T07:15:03.406233Z 0 [System] [MY-013602] [Server] Channel mysql_main configured to support TLS. Encrypted connections are now supported for this channel.
    2026-12-29T07:15:03.436633Z 0 [Warning] [MY-011810] [Server] Insecure configuration for --pid-file: Location '/var/run/mysqld' in the path is accessible to all OS users. Consider choosing a different directory.
    2026-12-29T07:15:03.701614Z 0 [System] [MY-010931] [Server] /usr/sbin/mysqld: ready for connections. Version: '8.4.13'  socket: '/var/run/mysqld/mysqld.sock'  port: 3306  MySQL Community Server - GPL.
    2026-12-29T07:15:03.703264Z 0 [System] [MY-011323] [Server] X Plugin ready for connections. Bind-address: '::' port: 33060, socket: /var/run/mysqld/mysqlx.sock

Команда:

    docker exec -i "${LAB_PREFIX}-mysql" sh -c \
      'MYSQL_PWD="$MYSQL_PASSWORD" mysql -ulab5 --default-character-set=utf8mb4 lab5' < sql/mysql.sql

Вивід: немає.

Команда:

    docker exec "${LAB_PREFIX}-mysql" sh -c \
      'MYSQL_PWD="$MYSQL_PASSWORD" mysql -ulab5 --default-character-set=utf8mb4 lab5 -e "SELECT * FROM student_record;"' 

Вивід:

    id      full_name       group_code
    1       Каміла  6.F2.25-pi-c2

## 4. Застосунок у двох мережах

Команда:

    vim app-private.env

Вивід: немає.

Команда:

    docker build -t "lab5-app:${LAB_PREFIX}" .

Вивід:

    [+] Building 74.1s (10/10) FINISHED
     => [internal] load build definition from Dockerfile
     => => transferring dockerfile: 202B
     => [internal] load metadata for docker.io/library/python:3.12-slim
     => [internal] load .dockerignore
     => => transferring context: 99B
     => [1/5] FROM docker.io/library/python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
     => => resolve docker.io/library/python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
     => => sha256:7e491ac8ab84d7386bdafa69ec97ad3503f4e0f958386f3b4174afb4d3ed9158 248B / 248B
     => => sha256:00bfd61f23e6dc859d54b11457108667a7c8e9714bb6d694d7b09b95d9da4964 12.13MB / 12.13MB
     => => sha256:a60f705b6f2be224b2b7e953f0ca53465e9738ff1e549a65b77864c3252bdfcd 1.25MB / 1.25MB
     => => sha256:95e67d9a68c49a4851abf3fb57c4ce47e2062edebb16dd0a4bd711b40f37a13b 29.93MB / 29.93MB
     => => extracting sha256:95e67d9a68c49a4851abf3fb57c4ce47e2062edebb16dd0a4bd711b40f37a13b
     => => extracting sha256:a60f705b6f2be224b2b7e953f0ca53465e9738ff1e549a65b77864c3252bdfcd
     => => extracting sha256:00bfd61f23e6dc859d54b11457108667a7c8e9714bb6d694d7b09b95d9da4964
     => => extracting sha256:7e491ac8ab84d7386bdafa69ec97ad3503f4e0f958386f3b4174afb4d3ed9158
     => [internal] load build context
     => => transferring context: 4.29kB
     => [2/5] WORKDIR /app
     => [3/5] COPY requirements.txt .
     => [4/5] RUN pip install --no-cache-dir -r requirements.txt
     => [5/5] COPY app.py .
     => exporting to image
     => => exporting layers
     => => exporting manifest sha256:e705bf9c41bca013be1f992c1974639e53257ffc6409a0839df87dcbeb719162
     => => exporting config sha256:a7cf3c70262768706169119a8b61a4d9c3fc5ae6094b3868a819506e703c6f57
     => => exporting attestation manifest sha256:d79d172a53e6d656db4f20979ec3ba551f27aa09f9d83ff6876017f2a8cda8f9
     => => exporting manifest list sha256:6f8c8d79c18a019d8fc95b3af0db558419984faaa154935fcbfd72bc2a075461
     => => naming to docker.io/library/lab5-app:lab5-kamila
     => => unpacking to docker.io/library/lab5-app:lab5-kamila

Команда:

    docker create --name "${LAB_PREFIX}-app-private" \
      --hostname "${LAB_PREFIX}-app-private" \
      --network "public-net-${LAB_PREFIX}" --env-file app-private.env \
      -p 127.0.0.1:8080:8080 "lab5-app:${LAB_PREFIX}"

Вивід:

    65d8f2153194750f7c735fcc015e8ecd3bdfef96cdec4e2439fe4d3747dcf20b

Команда:

    docker network connect "private-net-${LAB_PREFIX}" "${LAB_PREFIX}-app-private"

Вивід: немає.

Команда:

    docker start "${LAB_PREFIX}-app-private"

Вивід:

    lab5-kamila-app-private

Перевірка в браузері (http://127.0.0.1:8080):

    Лабораторна робота 5 — Docker Networking
    Студент: Каміла (6.F2.25-pi-c2)
    Hostname контейнера: lab5-kamila-app-private
    IPv4-адреси: 172.28.1.2, 172.29.1.3
    СКБД: mysql | Адреса: mysql_db:3306 | БД: lab5
    id | full_name | group_code
    1  | Каміла    | 6.F2.25-pi-c2

Команда:

    docker network inspect "public-net-${LAB_PREFIX}" "private-net-${LAB_PREFIX}"

Вивід:

    [
        {
            "Name": "public-net-lab5-kamila",
            "Id": "ebb8acbdfab2b4b1fa472888341b585bc0c459885b4245ac26340f1e13d738f3",
            "Created": "2026-12-29T09:03:29.290205573+02:00",
            "Scope": "local",
            "Driver": "bridge",
            "EnableIPv4": true,
            "EnableIPv6": false,
            "IPAM": {
                "Driver": "default",
                "Options": {},
                "Config": [
                    {
                        "Subnet": "172.28.1.0/24",
                        "Gateway": "172.28.1.1"
                    }
                ]
            },
            "Internal": false,
            "Attachable": false,
            "Ingress": false,
            "ConfigFrom": {
                "Network": ""
            },
            "ConfigOnly": false,
            "Options": {},
            "Labels": {},
            "Containers": {
                "65d8f2153194750f7c735fcc015e8ecd3bdfef96cdec4e2439fe4d3747dcf20b": {
                    "Name": "lab5-kamila-app-private",
                    "EndpointID": "84ce8bac766a89e7057b6f7b8f063d0963a8ab305f458268e2b6bf932873aaea",
                    "MacAddress": "12:7c:dd:c1:d3:36",
                    "IPv4Address": "172.28.1.2/24",
                    "IPv6Address": ""
                }

Вивід (продовження):

                ]
            },
            "Internal": true,
            "Attachable": false,
            "Ingress": false,
            "ConfigFrom": {
                "Network": ""
            },
            "ConfigOnly": false,
            "Options": {},
            "Labels": {},
            "Containers": {
                "5f4ddabcc863ee17bb67994305fd1d7e0c1a092721daecc99e10b5b7ca0a9ab6": {
                    "Name": "lab5-kamila-mysql",
                    "EndpointID": "83a5bb217fda94c4704ae06f66fac7ea95805da498d15cb901e7c8bcf9ac8e26",
                    "MacAddress": "6a:1f:d5:2e:d6:d7",
                    "IPv4Address": "172.29.1.2/24",
                    "IPv6Address": ""
                },
                "65d8f2153194750f7c735fcc015e8ecd3bdfef96cdec4e2439fe4d3747dcf20b": {
                    "Name": "lab5-kamila-app-private",
                    "EndpointID": "c703bc4c7fa9647de8f7529d13b56850ae876b1e0fc27c824a7767d1a29d423d",
                    "MacAddress": "56:b3:dd:ec:d4:65",
                    "IPv4Address": "172.29.1.3/24",
                    "IPv6Address": ""
                }
            },
            "Status": {
                "IPAM": {
                    "Subnets": {
                        "172.29.1.0/24": {
                            "IPsInUse": 5,
                            "DynamicIPsAvailable": 251
                        }
                    }
                }
            }
        }

Команда:

    docker inspect "${LAB_PREFIX}-app-private" --format '{{json .NetworkSettings.Networks}}' 

Вивід:

    {"private-net-lab5-kamila":{"IPAMConfig":{},"Links":null,"Aliases":[],"DriverOpts":{},"GwPriority":0,"NetworkID":"34f7de14a265304caf35a4589e148ac8027d793c8eee9d7f5548fac7208b8a8c","EndpointID":"c703bc4c7fa9647de8f7529d13b56850ae876b1e0fc27c824a7767d1a29d423d","Gateway":"","IPAddress":"172.29.1.3","MacAddress":"56:b3:dd:ec:d4:65","IPPrefixLen":24,"IPv6Gateway":"","GlobalIPv6Address":"","GlobalIPv6PrefixLen":0,"DNSNames":["lab5-kamila-app-private","65d8f2153194"]},"public-net-lab5-kamila":{"IPAMConfig":null,"Links":null,"Aliases":null,"DriverOpts":null,"GwPriority":0,"NetworkID":"ebb8acbdfab2b4b1fa472888341b585bc0c459885b4245ac26340f1e13d738f3","EndpointID":"84ce8bac766a89e7057b6f7b8f063d0963a8ab305f458268e2b6bf932873aaea","Gateway":"172.28.1.1","IPAddress":"172.28.1.2","MacAddress":"12:7c:dd:c1:d3:36","IPPrefixLen":24,"IPv6Gateway":"","GlobalIPv6Address":"","GlobalIPv6PrefixLen":0,"DNSNames":["lab5-kamila-app-private","65d8f2153194"]}}

Команда:

    docker inspect "${LAB_PREFIX}-mysql" --format '{{json .HostConfig.PortBindings}}' 

Вивід:

    {}

## 5. Перевірка залежності від приватної мережі

Команда:

    docker network disconnect "private-net-${LAB_PREFIX}" "${LAB_PREFIX}-app-private"

Вивід: немає.

Сторінка після від’єднання:

    Лабораторна робота 5 — Docker Networking
    Студент: Каміла (6.F2.25-pi-c2)
    Hostname контейнера: lab5-kamila-app-private
    IPv4-адреси: 172.28.1.2
    СКБД: mysql | Адреса: mysql_db:3306 | БД: lab5
    Помилка підключення: (2003, "Can't connect to MySQL server on 'mysql_db' ([Errno -3] Temporary failure in name resolution)")

Команда:

    docker network connect "private-net-${LAB_PREFIX}" "${LAB_PREFIX}-app-private"

Вивід: немає.

Сторінка після повторного підключення:

    Лабораторна робота 5 — Docker Networking
    Студент: Каміла (6.F2.25-pi-c2)
    Hostname контейнера: lab5-kamila-app-private
    IPv4-адреси: 172.28.1.2, 172.29.1.3
    СКБД: mysql | Адреса: mysql_db:3306 | БД: lab5
    id | full_name | group_code
    1  | Каміла    | 6.F2.25-pi-c2

Команда:

    docker stop "${LAB_PREFIX}-app-private" "${LAB_PREFIX}-mysql"

Вивід:

    lab5-kamila-app-private
    lab5-kamila-mysql

## 6. Архітектура 2. PostgreSQL у режимі host

Команда:

    docker volume create "${LAB_PREFIX}-postgres-data"

Вивід:

    lab5-kamila-postgres-data

Команда:

    docker run -d --name "${LAB_PREFIX}-postgres" --network host \
      --env-file postgres.env \
      -v "${LAB_PREFIX}-postgres-data:/var/lib/postgresql/data" \
      postgres:17-alpine

Вивід:

    Unable to find image 'postgres:17-alpine' locally
    17-alpine: Pulling from library/postgres
    7246a447f5c5: Pull complete
    da0a1c98e295: Pull complete
    bb61f8e6075d: Pull complete
    574f973f7101: Pull complete
    eeddd9e6ccef: Pull complete
    70b1bfeec3f8: Pull complete
    0acea3ff5eef: Pull complete
    213527543bc1: Pull complete
    50fae9c942c2: Pull complete
    ce171b17a857: Download complete
    67093b58b34e: Download complete
    Digest: sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    Status: Downloaded newer image for postgres:17-alpine
    27f71e1f87cb7bd16fe9809d9a3761c0dc39a57b91bb63ee949a635804c0b1f9

Команда:

    docker logs --tail 60 "${LAB_PREFIX}-postgres"

Вивід:

    The files belonging to this database system will be owned by user "postgres".
    This user must also own the server process.

    The database cluster will be initialized with locale "en_US.utf8".
    The default database encoding has accordingly been set to "UTF8".
    The default text search configuration will be set to "english".

    Data page checksums are disabled.

    fixing permissions on existing directory /var/lib/postgresql/data ... ok
    creating subdirectories ... ok
    selecting dynamic shared memory implementation ... posix
    selecting default "max_connections" ... 100
    selecting default "shared_buffers" ... 128MB
    selecting default time zone ... UTC
    creating configuration files ... ok
    running bootstrap script ... ok
    sh: line 0: locale: not found
    2026-12-29 07:53:40.405 UTC [33] WARNING:  no usable system locales were found
    performing post-bootstrap initialization ... ok
    syncing data to disk ... ok


    Success. You can now start the database server using:

        pg_ctl -D /var/lib/postgresql/data -l logfile start

    initdb: warning: enabling "trust" authentication for local connections
    initdb: hint: You can change this by editing pg_hba.conf or using the option -A, or --auth-local and --auth-host, the next time you run initdb.
    waiting for server to start....2026-12-29 07:53:48.864 UTC [39] LOG:  starting PostgreSQL 17.12 on x86_64-pc-linux-musl, compiled by gcc (Alpine 15.2.0) 15.2.0, 64-bit
    2026-12-29 07:53:48.921 UTC [39] LOG:  listening on Unix socket "/run/postgresql/.s.PGSQL.5432"
    2026-12-29 07:53:49.767 UTC [42] LOG:  database system was shut down at 2026-12-29 07:53:44 UTC
    2026-12-29 07:53:49.935 UTC [39] LOG:  database system is ready to accept connections
     done
    server started
    CREATE DATABASE


    /usr/local/bin/docker-entrypoint.sh: ignoring /docker-entrypoint-initdb.d/*

    2026-12-29 07:53:52.525 UTC [39] LOG:  received fast shutdown request
    waiting for server to shut down....2026-12-29 07:53:52.543 UTC [39] LOG:  aborting any active transactions
    2026-12-29 07:53:52.589 UTC [39] LOG:  background worker "logical replication launcher" (PID 45) exited with exit code 1
    2026-12-29 07:53:52.593 UTC [40] LOG:  shutting down
    2026-12-29 07:53:52.610 UTC [40] LOG:  checkpoint starting: shutdown immediate
    .2026-12-29 07:53:53.910 UTC [40] LOG:  checkpoint complete: wrote 935 buffers (5.7%); 0 WAL file(s) added, 0 removed, 0 recycled; write=0.532 s, sync=0.700 s, total=1.318 s; sync files=301, longest=0.023 s, average=0.003 s; distance=4339 kB, estimate=4339 kB; lsn=0/1942C00, redo lsn=0/1942C00
    2026-12-29 07:53:53.971 UTC [39] LOG:  database system is shut down
     done
    server stopped

    PostgreSQL init process complete; ready for start up.

    2026-12-29 07:53:54.782 UTC [1] LOG:  starting PostgreSQL 17.12 on x86_64-pc-linux-musl, compiled by gcc (Alpine 15.2.0) 15.2.0, 64-bit
    2026-12-29 07:53:54.784 UTC [1] LOG:  listening on IPv4 address "0.0.0.0", port 5432
    2026-12-29 07:53:54.785 UTC [1] LOG:  listening on IPv6 address "::", port 5432
    2026-12-29 07:53:54.802 UTC [1] LOG:  listening on Unix socket "/run/postgresql/.s.PGSQL.5432"
    2026-12-29 07:53:55.645 UTC [55] LOG:  database system was shut down at 2026-12-29 07:53:53 UTC
    2026-12-29 07:53:57.531 UTC [1] LOG:  database system is ready to accept connections

Команда:

    docker exec "${LAB_PREFIX}-postgres" pg_isready -h 127.0.0.1 -p 5432 -U lab5 -d lab5

Вивід:

    127.0.0.1:5432 - accepting connections

Команда:

    docker exec -i "${LAB_PREFIX}-postgres" \
      psql -U lab5 -d lab5 -v ON_ERROR_STOP=1 < sql/postgres.sql

Вивід:

    CREATE TABLE
    INSERT 0 1

Команда:

    docker exec "${LAB_PREFIX}-postgres" \
      psql -U lab5 -d lab5 -c 'SELECT * FROM student_record;' 

Вивід:

     id | full_name |  group_code
    ----+-----------+---------------
      1 | Каміла    | 6.F2.25-pi-c2
    (1 row)

## 7. Доступ застосунку до PostgreSQL через хост

Команда:

    vim app-host.env

Вивід: немає.

Команда:

    docker create --name "${LAB_PREFIX}-app-host" \
      --hostname "${LAB_PREFIX}-app-host" \
      --network "public-net-${LAB_PREFIX}" --env-file app-host.env \
      --add-host pg_db:host-gateway \
      -p 127.0.0.1:8080:8080 "lab5-app:${LAB_PREFIX}"

Вивід:

    97eba66f118700d879c80e7a03324f30718a7c2eae403b78dbfc17bc73cbe3de

Команда:

    docker start "${LAB_PREFIX}-app-host"

Вивід:

    lab5-kamila-app-host

Перевірка в браузері:

    Лабораторна робота 5 — Docker Networking
    Студент: Каміла (6.F2.25-pi-c2)
    Hostname контейнера: lab5-kamila-app-host
    IPv4-адреси: 172.28.1.2
    СКБД: postgres | Адреса: pg_db:5432 | БД: lab5
    id | full_name | group_code
    1  | Каміла    | 6.F2.25-pi-c2

Команда:

    docker inspect "${LAB_PREFIX}-app-host" --format '{{json .NetworkSettings.Networks}}' 

Вивід:

    {"public-net-lab5-kamila":{"IPAMConfig":null,"Links":null,"Aliases":null,"DriverOpts":null,"GwPriority":0,"NetworkID":"ebb8acbdfab2b4b1fa472888341b585bc0c459885b4245ac26340f1e13d738f3","EndpointID":"f2b0100a68103ac6980d8b7913d2f668d37a019f8685948858920acda108fec3","Gateway":"172.28.1.1","IPAddress":"172.28.1.2","MacAddress":"72:0e:df:8a:c7:77","IPPrefixLen":24,"IPv6Gateway":"","GlobalIPv6Address":"","GlobalIPv6PrefixLen":0,"DNSNames":["lab5-kamila-app-host","97eba66f1187"]}}

Команда:

    docker inspect "${LAB_PREFIX}-postgres" --format '{{.HostConfig.NetworkMode}}' 

Вивід:

    host

Команда:

    docker inspect "${LAB_PREFIX}-postgres" --format '{{json .HostConfig.PortBindings}}' 

Вивід:

    {}

Команда:

    docker exec "${LAB_PREFIX}-app-host" cat /etc/hosts

Вивід:

    127.0.0.1       localhost
    ::1     localhost ip6-localhost ip6-loopback
    fe00::  ip6-localnet
    ff00::  ip6-mcastprefix
    ff02::1 ip6-allnodes
    ff02::2 ip6-allrouters
    172.17.0.1      pg_db
    172.28.1.2      lab5-kamila-app-host

Команда:

    docker network inspect bridge --format '{{json .IPAM.Config}}'

Вивід:

    [{"Subnet":"172.17.0.0/16","Gateway":"172.17.0.1"}]

Команда:

    docker stop "${LAB_PREFIX}-postgres"

Вивід:

    lab5-kamila-postgres

Сторінка після зупинки PostgreSQL:

    Лабораторна робота 5 — Docker Networking
    Студент: Каміла (6.F2.25-pi-c2)
    Hostname контейнера: lab5-kamila-app-host
    IPv4-адреси: 172.28.1.2
    СКБД: postgres | Адреса: pg_db:5432 | БД: lab5
    Помилка підключення: connection failed: connection to server at "172.17.0.1", port 5432 failed: Connection refused Is the server running on that host and accepting TCP/IP connections?

## 8. Завершення роботи

Команда:

    docker stop "${LAB_PREFIX}-app-host" "${LAB_PREFIX}-postgres"

Вивід:

    lab5-kamila-app-host
    lab5-kamila-postgres

Команда:

    docker rm "${LAB_PREFIX}-app-private" "${LAB_PREFIX}-mysql" \
      "${LAB_PREFIX}-app-host" "${LAB_PREFIX}-postgres"

Вивід:

    lab5-kamila-app-private
    lab5-kamila-mysql
    lab5-kamila-app-host
    lab5-kamila-postgres

Команда:

    docker network rm "public-net-${LAB_PREFIX}" "private-net-${LAB_PREFIX}"

Вивід:

    public-net-lab5-kamila
    private-net-lab5-kamila

Команда:

    docker volume rm "${LAB_PREFIX}-mysql-data" "${LAB_PREFIX}-postgres-data"

Вивід:

    lab5-kamila-mysql-data
    lab5-kamila-postgres-data
