# Лабораторна робота № 6 - Docker Compose

## 1. Підготовка середовища

Команда:

    docker version

Вивід:

    Client: Docker Engine - Community
     Version:           29.10.2
     API version:       1.57
     Go version:        go1.27.5
     Git commit:        57d3ebd
     Built:             Thu Dec 10 20:26:27 2026
     OS/Arch:           linux/amd64
     Context:           default

    Server: Docker Engine - Community
     Engine:
      Version:          29.10.2
      API version:      1.57 (minimum version 1.40)
      Go version:       go1.27.5
      Git commit:       d47b472
      Built:            Thu Dec 10 20:26:21 2026
      OS/Arch:          linux/amd64
      Experimental:     false
     containerd:
      Version:          v2.4.3
      GitCommit:        4c315d1b6e22360ebab31214e9e4302f503988df
     runc:
      Version:          1.5.3
      GitCommit:        v1.5.3-0-g46365c62
     docker-init:
      Version:          0.19.0
      GitCommit:        de40ad0

Команда:

    docker compose version

Вивід:

    Docker Compose version v5.8.1

Команда:

    ss -ltn '( sport = :80 or sport = :443 )'

Вивід:

    State    Recv-Q    Send-Q    Local Address:Port    Peer Address:Port

Команда:

    git clone --depth 1 https://github.com/lisnayk/znu-lab-starters.git /tmp/znu-lab-starters

Вивід:

    Cloning into '/tmp/znu-lab-starters'...
    remote: Enumerating objects: 165, done.
    remote: Counting objects: 100% (165/165), done.
    remote: Compressing objects: 100% (120/120), done.
    remote: Total 165 (delta 27), reused 146 (delta 19), pack-reused 0 (from 0)
    Receiving objects: 100% (165/165), 10.22 MiB | 4.30 MiB/s, done.
    Resolving deltas: 100% (27/27), done.

Команда:

    cp -R /tmp/znu-lab-starters/conteinerization/labs/06-compose/starter/. .

## 2. Підготовка застосунку

Команда:

    docker build -t lab6-python-check ./python_app

Вивід:

    [+] Building 43.5s (10/10) FINISHED
     => [internal] load build definition from Dockerfile
     => => transferring dockerfile: 235B
     => [internal] load metadata for docker.io/library/python:3.13-slim
     => [internal] load .dockerignore
     => => transferring context: 2B
     => [1/5] FROM docker.io/library/python:3.13-slim@sha256:8ecf205d1da0963036b80808e1d91b2a92c6eb305ecf9e663b5b4934e33d0f1f
     => => resolve docker.io/library/python:3.13-slim@sha256:8ecf205d1da0963036b80808e1d91b2a92c6eb305ecf9e663b5b4934e33d0f1f
     => => sha256:4eff9693f1435b414630d37beac9b4d9a344001ea5021e198783314a590da22a 249B / 249B
     => => sha256:6412bac4b93d3440bb6a5fd6d6c1cef7f3c61cbede27e3b9f32937480ceaad42 11.93MB / 11.93MB
     => => sha256:44740977dfa3d34a6f7cd431e351d7c1b9e4db04e8ae10c500ecc517ebeb90d7 1.25MB / 1.25MB
     => => extracting sha256:44740977dfa3d34a6f7cd431e351d7c1b9e4db04e8ae10c500ecc517ebeb90d7
     => => extracting sha256:6412bac4b93d3440bb6a5fd6d6c1cef7f3c61cbede27e3b9f32937480ceaad42
     => => extracting sha256:4eff9693f1435b414630d37beac9b4d9a344001ea5021e198783314a590da22a
     => [internal] load build context
     => => transferring context: 1.19kB
     => [2/5] WORKDIR /app
     => [3/5] COPY requirements.txt .
     => [4/5] RUN pip install --no-cache-dir -r requirements.txt
     => [5/5] COPY . .
     => exporting to image
     => => exporting layers
     => => exporting manifest sha256:bb463a58e70e0e433177bb30b13dfd1d9de2081ae920a8cbd2463055d841e6fe
     => => exporting config sha256:804440836eb8250afd3bc6f0d7104919db7de26a9db78a0a5c8e21f7d15028f9
     => => exporting attestation manifest sha256:b45d0c81019d89a5527af39052c1eb7bc56ed707d2fb0127eb95202f18259666
     => => exporting manifest list sha256:c68e15a320aab83454f5f8aa4e1accdd40a9a087f6e655646a28cfe2e492d6b2
     => => naming to docker.io/library/lab6-python-check:latest
     => => unpacking to docker.io/library/lab6-python-check:latest

Команда:

    docker run -d --rm --name lab6-python-check -p 127.0.0.1:5050:5000 lab6-python-check

Вивід:

    66a0cc96f19e0a62a531b2cfa9d467927f4a22f86701ca3213bc55cd71ca3517

Команда:

    docker stop lab6-python-check

Вивід:

    lab6-python-check

Команда:

    docker image rm lab6-python-check

Вивід:

    Untagged: lab6-python-check:latest
    Deleted: sha256:c68e15a320aab83454f5f8aa4e1accdd40a9a087f6e655646a28cfe2e492d6b2

Команда:

    curl http://127.0.0.1:5050/articles

## 3. Одноразові задачі та томи

Команда:

    docker compose config

Вивід:

    name: lab6
    services:
      certboot:
        command:
          - $$CERT_GEN_COMMAND
        entrypoint:
          - /bin/sh
          - -c
        environment:
          CERT_GEN_COMMAND: openssl req -x509 -nodes -newkey rsa:2048 -days 365 -subj
            /CN=docker-compose.loc -addext subjectAltName=DNS:docker-compose.loc -keyout
            /certs/server.key -out /certs/server.crt
        image: alpine/openssl:3.5.9
        networks:
          default: null
        volumes:
          - type: volume
            source: certs
            target: /certs
            volume: {}
      frontend-build:
        command:
          - npm
          - run
          - build:all
        environment:
          VITE_ARTICLES_URL: https://docker-compose.loc/api/articles
          VITE_USERS_URL: https://docker-compose.loc/api/users
        image: node:24-alpine
        networks:
          default: null
        volumes:
          - type: bind
            source: /home/kamila/labs/Docker/lab6/frontend
            target: /app
            bind: {}
          - type: volume
            source: frontend-node-modules
            target: /app/node_modules
            volume: {}
          - type: volume
            source: frontend-dist
            target: /app/dist
            volume: {}
        working_dir: /app
    networks:
      default:
        name: lab6_default
    volumes:
      certs:
        name: lab6_certs
      frontend-dist:
        name: lab6_frontend-dist
      frontend-node-modules:
        name: lab6_frontend-node-modules

Команда:

    docker compose up certboot frontend-build

Вивід:

    [+] up 16/16
     ✔ Image alpine/openssl:3.5.9            Pulled
     ✔ Image node:24-alpine                  Pulled
     ✔ Network lab6_default                  Created
     ✔ Volume lab6_certs                     Created
     ✔ Volume lab6_frontend-dist             Created
     ✔ Volume lab6_frontend-node-modules     Created
     ✔ Container lab6-frontend-build-1       Created
     ✔ Container lab6-certboot-1             Created
    Attaching to certboot-1, frontend-build-1
    certboot-1  | -----
    certboot-1 exited with code 0
    frontend-build-1  | > lab6-frontend@1.0.0 build:all
    frontend-build-1  | > npm ci && npm run build
    frontend-build-1  | 
    frontend-build-1  | 
    frontend-build-1  | added 35 packages, and audited 36 packages in 19s
    frontend-build-1  | 
    frontend-build-1  | 9 packages are looking for funding
    frontend-build-1  |   run npm fund for details
    frontend-build-1  | 
    frontend-build-1  | found 0 vulnerabilities
    frontend-build-1  | 
    frontend-build-1  | > lab6-frontend@1.0.0 build
    frontend-build-1  | > vite build
    frontend-build-1  | 
    frontend-build-1  | vite v8.3.8 building client environment for production...
    frontend-build-1  | transforming...
    frontend-build-1  | ✓ 13 modules transformed.
    frontend-build-1  | rendering chunks...
    frontend-build-1  | computing gzip size...
    frontend-build-1  | dist/index.html                  0.53 kB │ gzip:  0.36 kB
    frontend-build-1  | dist/assets/index-dgDjbNGk.css   0.03 kB │ gzip:  0.05 kB
    frontend-build-1  | dist/assets/index-o6rClE9Z.js   65.93 kB │ gzip: 25.87 kB
    frontend-build-1  | 
    frontend-build-1  | ✓ built in 4.02s
    frontend-build-1  | npm notice
    frontend-build-1  | npm notice New major version of npm available! 11.21.3 -> 12.2.3
    frontend-build-1  | npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
    frontend-build-1  | npm notice To update run: npm install -g npm@12.2.3
    frontend-build-1  | npm notice
    frontend-build-1 exited with code 0

Команда:

    docker compose ps --all

Вивід:

    NAME                    IMAGE                  COMMAND                  SERVICE          CREATED         STATUS                     PORTS
    lab6-certboot-1         alpine/openssl:3.5.9   "/bin/sh -c $CERT_GE…"   certboot         3 minutes ago   Exited (0) 3 minutes ago
    lab6-frontend-build-1   node:24-alpine         "docker-entrypoint.s…"   frontend-build   3 minutes ago   Exited (0) 2 minutes ago

Команда:

    docker run --rm -v lab6_certs:/data alpine:3.22 ls -l /data

Вивід:

    Unable to find image 'alpine:3.22' locally
    3.22: Pulling from library/alpine
    710f3da1112f: Pull complete
    41efde5237a6: Download complete
    f270d3a86df5: Download complete
    Digest: sha256:49340b346798875b5592e5d420241f2f9cfba5f47e62ebb1446a1b34734e898f
    Status: Downloaded newer image for alpine:3.22
    total 8
    -rw-r--r--    1 root     root          1180 Dec 29 18:32 server.crt
    -rw-------    1 root     root          1704 Dec 29 18:32 server.key

Команда:

    docker run --rm -v lab6_frontend-dist:/data alpine:3.22 ls -l /data

Вивід:

    total 16
    drwxr-xr-x    2 root     root          4096 Dec 29 18:32 assets
    -rw-rw-r--    1 1000     1000          4286 Dec 29 18:32 favicon.ico
    -rw-r--r--    1 root     root           533 Dec 29 18:32 index.html

## 4. API та база даних

Команда:

    docker compose config

Вивід:

    name: lab6
    services:
      certboot:
        command:
          - $$CERT_GEN_COMMAND
        entrypoint:
          - /bin/sh
          - -c
        environment:
          CERT_GEN_COMMAND: openssl req -x509 -nodes -newkey rsa:2048 -days 365 -subj
            /CN=docker-compose.loc -addext subjectAltName=DNS:docker-compose.loc -keyout
            /certs/server.key -out /certs/server.crt
        image: alpine/openssl:3.5.9
        networks:
          default: null
        volumes:
          - type: volume
            source: certs
            target: /certs
            volume: {}
      frontend-build:
        command:
          - npm
          - run
          - build:all
        environment:
          VITE_ARTICLES_URL: https://docker-compose.loc/api/articles
          VITE_USERS_URL: https://docker-compose.loc/api/users
        image: node:24-alpine
        networks:
          default: null
        volumes:
          - type: bind
            source: /home/kamila/labs/Docker/lab6/frontend
            target: /app
            bind: {}
          - type: volume
            source: frontend-node-modules
            target: /app/node_modules
            volume: {}
          - type: volume
            source: frontend-dist
            target: /app/dist
            volume: {}
        working_dir: /app
      mysql:
        environment:
          MYSQL_DATABASE: mydb
          MYSQL_PASSWORD: "***"
          MYSQL_ROOT_PASSWORD: "***"
          MYSQL_USER: app
        image: mysql:8.4
        networks:
          back: null
        volumes:
          - type: volume
            source: db-data
            target: /var/lib/mysql
            volume: {}
          - type: bind
            source: /home/kamila/labs/Docker/lab6/php_app/init
            target: /docker-entrypoint-initdb.d
            read_only: true
            bind: {}
        healthcheck:
          test:
            - CMD-SHELL
            - mysqladmin ping -h 127.0.0.1 -u$$MYSQL_USER -p$$MYSQL_PASSWORD --silent
          timeout: 5s
          interval: 5s
          retries: 10
          start_period: 30s

Вивід (продовження):

        networks:
          back: null
          front: null
        volumes:
          - type: bind
            source: /home/kamila/labs/Docker/lab6/php_app
            target: /app
            read_only: true
            bind: {}
        depends_on:
          mysql:
            condition: service_healthy
            required: true
      python-app:
        networks:
          front: null
        build:
          context: /home/kamila/labs/Docker/lab6/python_app
          dockerfile: Dockerfile
    networks:
      back:
        name: lab6_back
      default:
        name: lab6_default
      front:
        name: lab6_front
    volumes:
      certs:
        name: lab6_certs
      db-data:
        name: lab6_db-data
      frontend-dist:
        name: lab6_frontend-dist
      frontend-node-modules:
        name: lab6_frontend-node-modules

Команда:

    docker compose up -d --build python-app php-app mysql

Вивід:

    [+] Building 5.0s (12/12) FINISHED
     => [internal] load local bake definitions
     => => reading from stdin 542B
     => [internal] load build definition from Dockerfile
     => => transferring dockerfile: 235B
     => [internal] load metadata for docker.io/library/python:3.13-slim
     => [internal] load .dockerignore
     => => transferring context: 2B
     => [1/5] FROM docker.io/library/python:3.13-slim@sha256:8ecf205d1da0963036b80808e1d91b2a92c6eb305ecf9e663b5b4934e33d0f1f
     => => resolve docker.io/library/python:3.13-slim@sha256:8ecf205d1da0963036b80808e1d91b2a92c6eb305ecf9e663b5b4934e33d0f1f
     => [internal] load build context
     => => transferring context: 122B
     => CACHED [2/5] WORKDIR /app
     => CACHED [3/5] COPY requirements.txt .
     => CACHED [4/5] RUN pip install --no-cache-dir -r requirements.txt
     => CACHED [5/5] COPY . .
     => exporting to image
     => => exporting layers
     => => exporting manifest sha256:8c3aa0e55cfe7b0df8db29f797a6dd84d045b70fa455f268a22ad657908540af
     => => exporting config sha256:618ea0d6cf4ddb77c77413fb66db928d6ced203153360381650aefea7280604d
     => => exporting attestation manifest sha256:711c605f03d9fa60ae32c91f66cb3b90cad9830d3cabd8ddce08ecf532828979
     => => exporting manifest list sha256:a0f06011dd4cfe1d2332f42b65429098dde6431cd7b292a6b776da139368b17d
     => => naming to docker.io/library/lab6-python-app:latest
     => => unpacking to docker.io/library/lab6-python-app:latest
     => resolving provenance for metadata file
    [+] up 4/4
     ✔ Image lab6-python-app       Built
     ✔ Container lab6-mysql-1      Healthy
     ✔ Container lab6-python-app-1 Running
     ✔ Container lab6-php-app-1    Started

Команда:

    docker compose ps

Вивід:

    NAME                IMAGE                                                                     COMMAND                  SERVICE      CREATED          STATUS                    PORTS
    lab6-mysql-1        mysql:8.4                                                                 "docker-entrypoint.s…"   mysql        17 minutes ago   Up 17 minutes (healthy)   3306/tcp, 33060/tcp
    lab6-php-app-1      webdevops/php-apache:8.4                                                  "/entrypoint supervi…"   php-app      17 minutes ago   Up 13 minutes             80/tcp, 443/tcp, 9000/tcp
    lab6-python-app-1   sha256:7f15e0ff5411841673c11b34c72e511a66120907493a0954cf4addba3ef3f310   "flask run --host 0.…"   python-app   17 minutes ago   Up 17 minutes             5000/tcp

## 5. Вебсервер і запуск проєкту

Команда:

    docker compose config

Вивід:

    name: lab6
    services:
      certboot:
        command:
          - $$CERT_GEN_COMMAND
        entrypoint:
          - /bin/sh
          - -c
        environment:
          CERT_GEN_COMMAND: openssl req -x509 -nodes -newkey rsa:2048 -days 365 -subj
            /CN=docker-compose.loc -addext subjectAltName=DNS:docker-compose.loc -keyout
            /certs/server.key -out /certs/server.crt
        image: alpine/openssl:3.5.9
        networks:
          default: null
        volumes:
          - type: volume
            source: certs
            target: /certs
            volume: {}
      frontend-build:
        command:
          - npm
          - run
          - build:all
        environment:
          VITE_ARTICLES_URL: https://docker-compose.loc/api/articles
          VITE_USERS_URL: https://docker-compose.loc/api/users
        image: node:24-alpine
        networks:
          default: null
        volumes:
          - type: bind
            source: /home/kamila/labs/Docker/lab6/frontend
            target: /app
            bind: {}

Вивід (продовження):

            required: true
          php-app:
            condition: service_started
            required: true
          python-app:
            condition: service_started
            required: true
        ports:
          - mode: ingress
            target: 80
            published: "80"
            protocol: tcp
          - mode: ingress
            target: 443
            published: "443"
            protocol: tcp
    networks:
      back:
        name: lab6_back
      default:
        name: lab6_default
      front:
        name: lab6_front
    volumes:
      certs:
        name: lab6_certs
      db-data:
        name: lab6_db-data
      frontend-dist:
        name: lab6_frontend-dist
      frontend-node-modules:
        name: lab6_frontend-node-modules
    configs:
      nginx-config:
        name: lab6_nginx-config
        file: /home/kamila/labs/Docker/lab6/nginx/nginx.conf

Команда:

    docker compose down

Вивід:

    [+] down 5/5
     ✔ Container lab6-php-app-1    Removed
     ✔ Container lab6-python-app-1 Removed
     ✔ Container lab6-mysql-1      Removed
     ✔ Network lab6_front          Removed
     ✔ Network lab6_back           Removed

Команда:

    docker compose up -d --build

Вивід:

    [+] up 11/11
     ✔ Image nginx:1.28-alpine Pulled
    [+] Building 5.7s (12/12) FINISHED
     => [internal] load local bake definitions
     => => reading from stdin 542B
     => [internal] load build definition from Dockerfile
     => => transferring dockerfile: 235B
     => [internal] load metadata for docker.io/library/python:3.13-slim
     => [internal] load .dockerignore
     => => transferring context: 2B
     => [1/5] FROM docker.io/library/python:3.13-slim@sha256:8ecf205d1da0963036b80808e1d91b2a92c6eb305ecf9e663b5b4934e33d0f1f
     => => resolve docker.io/library/python:3.13-slim@sha256:8ecf205d1da0963036b80808e1d91b2a92c6eb305ecf9e663b5b4934e33d0f1f
     => [internal] load build context
     => => transferring context: 122B
     => CACHED [2/5] WORKDIR /app
     => CACHED [3/5] COPY requirements.txt .
     => CACHED [4/5] RUN pip install --no-cache-dir -r requirements.txt
     => CACHED [5/5] COPY . .
     => exporting to image
     => => exporting layers
     => => exporting manifest sha256:8c3aa0e55cfe7b0df8db29f797a6dd84d045b70fa455f268a22ad657908540af
     => => exporting config sha256:618ea0d6cf4ddb77c77413fb66db928d6ced203153360381650aefea7280604d
     => => exporting attestation manifest sha256:93150aaa2fb8aa936c78e9ec8c548a9e991e832aa1929cc0af8dd9cda6088d4c
     => => exporting manifest list sha256:2e10dd427989e71257f2430e6a92808bd73555337db8dc49b4d87d2e8bc5fd6a
     => => naming to docker.io/library/lab6-python-app:latest
     => => unpacking to docker.io/library/lab6-python-app:latest
     => resolving provenance for metadata file
    [+] up 24/24
     ✔ Image nginx:1.28-alpine               Pulled
     ✔ Image lab6-python-app                 Built
     ✔ Network lab6_back                     Created
     ✔ Network lab6_default                  Created
     ✔ Network lab6_front                    Created
     ✔ Volume lab6_certs                     Created
     ✔ Volume lab6_frontend-dist             Created
     ✔ Volume lab6_frontend-node-modules     Created
     ✔ Container lab6-mysql-1                Healthy
     ✔ Container lab6-certboot-1             Exited
     ✔ Container lab6-frontend-build-1       Exited
     ✔ Container lab6-python-app-1           Started
     ✔ Container lab6-php-app-1              Started
     ✔ Container lab6-web-1                  Started

Команда:

    docker compose ps --all

Вивід:

    NAME                    IMAGE                      COMMAND                  SERVICE          CREATED         STATUS                          PORTS
    lab6-certboot-1         alpine/openssl:3.5.9       "/bin/sh -c $CERT_GE…"   certboot         2 minutes ago   Exited (0) 2 minutes ago
    lab6-frontend-build-1   node:24-alpine             "docker-entrypoint.s…"   frontend-build   2 minutes ago   Exited (0) About a minute ago
    lab6-mysql-1            mysql:8.4                  "docker-entrypoint.s…"   mysql            2 minutes ago   Up 2 minutes (healthy)          3306/tcp, 33060/tcp
    lab6-php-app-1          webdevops/php-apache:8.4   "/entrypoint supervi…"   php-app          2 minutes ago   Up About a minute               80/tcp, 443/tcp, 9000/tcp
    lab6-python-app-1       lab6-python-app            "flask run --host 0.…"   python-app       2 minutes ago   Up 2 minutes                    5000/tcp
    lab6-web-1              nginx:1.28-alpine          "/docker-entrypoint.…"   web              2 minutes ago   Up About a minute               0.0.0.0:80->80/tcp, [::]:80->80/tcp, 0.0.0.0:443->443/tcp, [::]:443->443/tcp

## 6. Перевірка застосунку

Адреса в браузері:

    https://docker-compose.loc

Команда:

    curl -k https://docker-compose.loc/api/articles

Вивід:

    [{"description":"This is a short description of the first article.","image":"https://picsum.photos/id/1/300/200","title":"First Article"},{"description":"This is a short description of the second article.","image":"https://picsum.photos/id/11/300/200","title":"Second Article"},{"description":"This is a short description of the third article.","image":"https://picsum.photos/id/20/300/200","title":"Third Article"}]

Команда:

    curl -k https://docker-compose.loc/api/users

Вивід:

    [{"id":"1","username":"johndoe","email":"johndoe@example.com","image":"https:\/\/picsum.photos\/id\/64\/300\/300"},{"id":"2","username":"janedoe","email":"janedoe@example.com","image":"https:\/\/picsum.photos\/id\/65\/300\/300"},{"id":"3","username":"bobsmith","email":"bobsmith@example.com","image":"https:\/\/picsum.photos\/id\/342\/300\/300"},{"id":"4","username":"alicesmith","email":"alicesmith@example.com","image":"https:\/\/picsum.photos\/id\/375\/300\/300"},{"id":"5","username":"gorb","email":"k.gorb@example.com","image":"https:\/\/picsum.photos\/id\/100\/300\/300"}]

Команда:

    curl -I http://docker-compose.loc

Вивід:

    HTTP/1.1 301 Moved Permanently
    Server: nginx/1.28.3
    Date: Tue, 29 Dec 2026 19:45:00 GMT
    Content-Type: text/html
    Content-Length: 169
    Connection: keep-alive
    Location: https://docker-compose.loc/

## 7. Розділення мереж

Команда:

    docker compose exec web getent hosts mysql; echo "код завершення: $?"

Вивід:

    код завершення: 2

Команда:

    docker compose exec php-app getent hosts mysql

Вивід:

    172.18.0.2      mysql

Команда:

    docker compose ps

Вивід:

    NAME                IMAGE                      COMMAND                  SERVICE      CREATED          STATUS                    PORTS
    lab6-mysql-1        mysql:8.4                  "docker-entrypoint.s…"   mysql        14 minutes ago   Up 13 minutes (healthy)   3306/tcp, 33060/tcp
    lab6-php-app-1      webdevops/php-apache:8.4   "/entrypoint supervi…"   php-app      13 minutes ago   Up 13 minutes             80/tcp, 443/tcp, 9000/tcp
    lab6-python-app-1   lab6-python-app            "flask run --host 0.…"   python-app   14 minutes ago   Up 13 minutes             5000/tcp
    lab6-web-1          nginx:1.28-alpine          "/docker-entrypoint.…"   web          13 minutes ago   Up 12 minutes             0.0.0.0:80->80/tcp, [::]:80->80/tcp, 0.0.0.0:443->443/tcp, [::]:443->443/tcp

## 8. Збереження даних

Команда:

    docker compose exec mysql mysql -u app -p mydb

Вивід:

    Enter password:
    Reading table information for completion of table and column names
    You can turn off this feature to get a quicker startup with -A

    Welcome to the MySQL monitor.  Commands end with ; or \g.
    Your MySQL connection id is 172
    Server version: 8.4.13 MySQL Community Server - GPL

    Copyright (c) 2000, 2026, Oracle and/or its affiliates.

    Oracle is a registered trademark of Oracle Corporation and/or its
    affiliates. Other names may be trademarks of their respective
    owners.

    Type 'help;' or '\h' for help. Type '\c' to clear the current input statement.

    mysql> INSERT INTO users (username, email) VALUES ('lab6-test', 'test@example.com');
    Query OK, 1 row affected (0.42 sec)

    mysql> exit
    Bye

Команда:

    docker compose down

Вивід:

    [+] down 9/9
     ✔ Container lab6-web-1            Removed
     ✔ Container lab6-python-app-1     Removed
     ✔ Container lab6-certboot-1       Removed
     ✔ Container lab6-frontend-build-1 Removed
     ✔ Container lab6-php-app-1        Removed
     ✔ Container lab6-mysql-1          Removed
     ✔ Network lab6_front              Removed
     ✔ Network lab6_back               Removed
     ✔ Network lab6_default            Removed

Команда:

    docker compose up -d --wait

Вивід:

    [+] up 9/9
     ✔ Network lab6_back               Created
     ✔ Network lab6_default            Created
     ✔ Network lab6_front              Created
     ✔ Container lab6-python-app-1     Healthy
     ✔ Container lab6-frontend-build-1 Exited
     ✔ Container lab6-certboot-1       Exited
     ✔ Container lab6-mysql-1          Healthy
     ✔ Container lab6-php-app-1        Healthy
     ✔ Container lab6-web-1            Healthy

Команда:

    curl -k https://docker-compose.loc/api/users

Вивід:

    [{"id":"1","username":"johndoe","email":"johndoe@example.com","image":"https:\/\/picsum.photos\/id\/64\/300\/300"},{"id":"2","username":"janedoe","email":"janedoe@example.com","image":"https:\/\/picsum.photos\/id\/65\/300\/300"},{"id":"3","username":"bobsmith","email":"bobsmith@example.com","image":"https:\/\/picsum.photos\/id\/342\/300\/300"},{"id":"4","username":"alicesmith","email":"alicesmith@example.com","image":"https:\/\/picsum.photos\/id\/375\/300\/300"},{"id":"5","username":"gorb","email":"k.gorb@example.com","image":"https:\/\/picsum.photos\/id\/100\/300\/300"},{"id":"6","username":"lab6-test","email":"test@example.com","image":null}]

Команда:

    docker compose down --volumes

Вивід:

    [+] down 13/13
     ✔ Container lab6-web-1                  Removed
     ✔ Container lab6-python-app-1           Removed
     ✔ Container lab6-php-app-1              Removed
     ✔ Container lab6-frontend-build-1       Removed
     ✔ Container lab6-certboot-1             Removed
     ✔ Container lab6-mysql-1                Removed
     ✔ Network lab6_back                     Removed
     ✔ Volume lab6_certs                     Removed
     ✔ Volume lab6_frontend-dist             Removed
     ✔ Network lab6_default                  Removed
     ✔ Network lab6_front                    Removed
     ✔ Volume lab6_db-data                   Removed
     ✔ Volume lab6_frontend-node-modules     Removed

Команда:

    docker compose up -d --wait

Вивід:

    [+] up 6/6
     ✔ Container lab6-mysql-1          Healthy
     ✔ Container lab6-python-app-1     Healthy
     ✔ Container lab6-certboot-1       Exited
     ✔ Container lab6-frontend-build-1 Exited
     ✔ Container lab6-php-app-1        Healthy
     ✔ Container lab6-web-1            Healthy

Команда:

    curl -k https://docker-compose.loc/api/users

Вивід:

    [{"id":"1","username":"johndoe","email":"johndoe@example.com","image":"https:\/\/picsum.photos\/id\/64\/300\/300"},{"id":"2","username":"janedoe","email":"janedoe@example.com","image":"https:\/\/picsum.photos\/id\/65\/300\/300"},{"id":"3","username":"bobsmith","email":"bobsmith@example.com","image":"https:\/\/picsum.photos\/id\/342\/300\/300"},{"id":"4","username":"alicesmith","email":"alicesmith@example.com","image":"https:\/\/picsum.photos\/id\/375\/300\/300"},{"id":"5","username":"gorb","email":"k.gorb@example.com","image":"https:\/\/picsum.photos\/id\/100\/300\/300"}]

## 9. Завершення роботи

Команда:

    docker compose down --volumes

Вивід:

    [+] down 13/13
     ✔ Container lab6-web-1                  Removed
     ✔ Container lab6-frontend-build-1       Removed
     ✔ Container lab6-php-app-1              Removed
     ✔ Container lab6-python-app-1           Removed
     ✔ Container lab6-certboot-1             Removed
     ✔ Container lab6-mysql-1                Removed
     ✔ Volume lab6_frontend-dist             Removed
     ✔ Volume lab6_frontend-node-modules     Removed
     ✔ Network lab6_default                  Removed
     ✔ Network lab6_back                     Removed
     ✔ Network lab6_front                    Removed
     ✔ Volume lab6_db-data                   Removed
     ✔ Volume lab6_certs                     Removed

Команда:

    docker image rm lab6-python-app

Вивід:

    Untagged: lab6-python-app:latest
    Deleted: sha256:2e10dd427989e71257f2430e6a92808bd73555337db8dc49b4d87d2e8bc5fd6a

Команда:

    docker compose ps --all

Вивід:

    NAME      IMAGE     COMMAND   SERVICE   CREATED   STATUS    PORTS

Команда:

    docker volume ls --filter label=com.docker.compose.project=lab6

Вивід:

    DRIVER    VOLUME NAME
