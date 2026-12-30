# Лабораторна робота № 3 — Docker-образи та реєстри

## 1. Підготовка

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
     Images: 8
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

## 2. Dockerfile вебсервера

Команда:

    docker run --rm ubuntu:24.04 sh -c "apt-get update && apt-get install -y --no-install-recommends nginx && rm -rf /var/lib/apt/lists/* && nginx -V 2>&1 | head -3"

Вивід:

    Unable to find image 'ubuntu:24.04' locally
    24.04: Pulling from library/ubuntu
    973cd1c1109b: Pull complete
    88657e69aee8: Download complete
    Digest: sha256:541f4bc68ba6724c7bbf055e3f8e9fd1be134f690a5521a22e7904249ed82f09
    Status: Downloaded newer image for ubuntu:24.04
    Get:1 http://archive.ubuntu.com/ubuntu noble InRelease [256 kB]
    Get:2 http://security.ubuntu.com/ubuntu noble-security InRelease [126 kB]
    Get:3 http://archive.ubuntu.com/ubuntu noble-updates InRelease [126 kB]
    Get:4 http://archive.ubuntu.com/ubuntu noble-backports InRelease [126 kB]
    Get:5 http://security.ubuntu.com/ubuntu noble-security/restricted amd64 Packages [2447 kB]
    Get:6 http://archive.ubuntu.com/ubuntu noble/multiverse amd64 Packages [331 kB]
    Get:7 http://archive.ubuntu.com/ubuntu noble/restricted amd64 Packages [117 kB]
    Get:8 http://archive.ubuntu.com/ubuntu noble/main amd64 Packages [1808 kB]
    Get:9 http://archive.ubuntu.com/ubuntu noble/universe amd64 Packages [19.3 MB]
    Get:10 http://security.ubuntu.com/ubuntu noble-security/universe amd64 Packages [1646 kB]
    Get:11 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages [1973 kB]
    Get:12 http://security.ubuntu.com/ubuntu noble-security/main amd64 Packages [1625 kB]
    Get:13 http://security.ubuntu.com/ubuntu noble-security/multiverse amd64 Packages [68.4 kB]
    Get:14 http://archive.ubuntu.com/ubuntu noble-updates/restricted amd64 Packages [2655 kB]
    Get:15 http://archive.ubuntu.com/ubuntu noble-updates/multiverse amd64 Packages [61.4 kB]
    Get:16 http://archive.ubuntu.com/ubuntu noble-updates/universe amd64 Packages [2241 kB]
    Get:17 http://archive.ubuntu.com/ubuntu noble-backports/universe amd64 Packages [40.8 kB]
    Get:18 http://archive.ubuntu.com/ubuntu noble-backports/multiverse amd64 Packages [669 B]
    Get:19 http://archive.ubuntu.com/ubuntu noble-backports/main amd64 Packages [78.2 kB]
    Fetched 35.0 MB in 16s (2219 kB/s)
    Reading package lists...
    Reading package lists...
    Building dependency tree...
    Reading state information...
    The following additional packages will be installed:
      iproute2 libbpf1 libcap2-bin libelf1t64 libmnl0 libxtables12 nginx-common
    Suggested packages:
      iproute2-doc python3:any fcgiwrap nginx-doc ssl-cert
    Selecting previously unselected package nginx-common.
    Preparing to unpack .../6-nginx-common_1.24.0-2ubuntu7.23_all.deb ...
    Unpacking nginx-common (1.24.0-2ubuntu7.23) ...
    Selecting previously unselected package nginx.
    Preparing to unpack .../7-nginx_1.24.0-2ubuntu7.23_amd64.deb ...
    Unpacking nginx (1.24.0-2ubuntu7.23) ...
    Setting up nginx-common (1.24.0-2ubuntu7.23) ...
    debconf: unable to initialize frontend: Dialog
    debconf: (TERM is not set, so the dialog frontend is not usable.)
    debconf: falling back to frontend: Readline
    debconf: unable to initialize frontend: Readline
    debconf: (Can't locate Term/ReadLine.pm in @INC (you may need to install the Term::ReadLine module) (@INC entries checked: /etc/perl /usr/local/lib/x86_64-linux-gnu/perl/5.38.2 /usr/local/share/perl/5.38.2 /usr/lib/x86_64-linux-gnu/perl5/5.38 /usr/share/perl5 /usr/lib/x86_64-linux-gnu/perl-base /usr/lib/x86_64-linux-gnu/perl/5.38 /usr/share/perl/5.38 /usr/local/lib/site_perl) at /usr/share/perl5/Debconf/FrontEnd/Readline.pm line 8.)
    debconf: falling back to frontend: Teletype
    Setting up libelf1t64:amd64 (0.190-1.1ubuntu0.2) ...
    Setting up libcap2-bin (1:2.66-5ubuntu2.4) ...
    Setting up libmnl0:amd64 (1.0.5-2build1) ...
    Setting up libxtables12:amd64 (1.8.10-3ubuntu2) ...
    Setting up libbpf1:amd64 (1:1.3.0-2ubuntu0.1) ...
    Setting up iproute2 (6.1.0-1ubuntu6.4) ...
    debconf: unable to initialize frontend: Dialog
    debconf: (TERM is not set, so the dialog frontend is not usable.)
    debconf: falling back to frontend: Readline
    debconf: unable to initialize frontend: Readline
    debconf: (Can't locate Term/ReadLine.pm in @INC (you may need to install the Term::ReadLine module) (@INC entries checked: /etc/perl /usr/local/lib/x86_64-linux-gnu/perl/5.38.2 /usr/local/share/perl/5.38.2 /usr/lib/x86_64-linux-gnu/perl5/5.38 /usr/share/perl5 /usr/lib/x86_64-linux-gnu/perl-base /usr/lib/x86_64-linux-gnu/perl/5.38 /usr/share/perl/5.38 /usr/local/lib/site_perl) at /usr/share/perl5/Debconf/FrontEnd/Readline.pm line 8.)
    debconf: falling back to frontend: Teletype
    Setting up nginx (1.24.0-2ubuntu7.23) ...
    invoke-rc.d: could not determine current runlevel
    invoke-rc.d: policy-rc.d denied execution of start.
    Processing triggers for libc-bin (2.39-0ubuntu8.13) ...
    nginx version: nginx/1.24.0 (Ubuntu)
    built with OpenSSL 3.0.13 30 Jan 2024
    TLS SNI support enabled

## 3. Збірка та перевірка

Команда:

    docker build -t kamila/ubuntu-nginx:1.0 .

Вивід:

    [+] Building 54.7s (8/8) FINISHED
     => [internal] load build definition from Dockerfile
     => => transferring dockerfile: 338B
     => [internal] load metadata for docker.io/library/ubuntu:24.04
     => [internal] load .dockerignore
     => => transferring context: 2B
     => [1/3] FROM docker.io/library/ubuntu:24.04@sha256:541f4bc68ba6724c7bbf055e3f8e9fd1be134f690a5521a22e7904249ed82f09
     => => resolve docker.io/library/ubuntu:24.04@sha256:541f4bc68ba6724c7bbf055e3f8e9fd1be134f690a5521a22e7904249ed82f09
     => [internal] load build context
     => => transferring context: 313B
     => [2/3] RUN apt-get update && apt-get install -y --no-install-recommends nginx && rm -rf /var/lib/apt/lists/*
     => [3/3] COPY index.html /var/www/html/index.html
     => exporting to image
     => => exporting layers
     => => exporting manifest sha256:46e940dee08d8dc552df59b1c873ef36f8e4ce95998388807c1a1bc73d463855
     => => exporting config sha256:8b5fbcb16e0c03e8798023eed28da8099d9e2588a1fe7961bf466e30ab1ee0df
     => => exporting attestation manifest sha256:78ff1da40d30186983e1d63267ceb029aab19ccd0924f4a8f422be1a140a7aa7
     => => exporting manifest list sha256:132211d662661c77d6eb692421f6bd0b3e082bd74073aa26433453fd467c4cdd
     => => naming to docker.io/kamila/ubuntu-nginx:1.0
     => => unpacking to docker.io/kamila/ubuntu-nginx:1.0

Команда:

    docker images

Вивід:

    IMAGE                     ID             DISK USAGE   CONTENT SIZE   EXTRA
    kamila/ubuntu-nginx:1.0   132211d66266        127MB         32.3MB

Команда:

    docker run -d -p 8080:80 --name kamila-web kamila/ubuntu-nginx:1.0

Вивід:

    d6924e02a1ec7198535d44a0d7a62e92f2f52edaa31ef65f8df1114c15288c98

Команда:

    docker ps

Вивід:

    CONTAINER ID   IMAGE                     COMMAND                  CREATED          STATUS          PORTS                                     NAMES
    d6924e02a1ec   kamila/ubuntu-nginx:1.0   "nginx -g 'daemon of…"   19 seconds ago   Up 17 seconds   0.0.0.0:8080->80/tcp, [::]:8080->80/tcp   kamila-web

Команда:

    curl -i http://localhost:8080

Вивід:

    HTTP/1.1 200 OK
    Server: nginx/1.24.0 (Ubuntu)
    Date: Tue, 29 Dec 2026 23:43:51 GMT
    Content-Type: text/html
    Content-Length: 274
    Last-Modified: Tue, 29 Dec 2026 23:27:20 GMT
    Connection: keep-alive
    ETag: "6b3441d8-112"
    Accept-Ranges: bytes

    <!doctype html>
    <html lang="uk">
    <head><meta charset="utf-8"><title>Lab 3 v1.1 — Kamila Gorb</title></head>
    <body><h1>Лабораторна робота 3</h1><p>Студентка: Каміла Горб | Група: 6.F2.25-pi-c2 | Варіант 1</p></body>
    </html>

Команда:

    docker history kamila/ubuntu-nginx:1.0

Вивід:

    IMAGE          CREATED         CREATED BY                                      SIZE      COMMENT
    132211d66266   9 minutes ago   CMD ["nginx" "-g" "daemon off;"]                0B        buildkit.dockerfile.v0
    <missing>      9 minutes ago   EXPOSE 80/tcp                                   0B        buildkit.dockerfile.v0
    <missing>      9 minutes ago   COPY index.html /var/www/html/index.html # b…   20.5kB    buildkit.dockerfile.v0
    <missing>      9 minutes ago   RUN /bin/sh -c apt-get update && apt-get ins…   7.19MB    buildkit.dockerfile.v0
    <missing>      9 minutes ago   LABEL org.opencontainers.image.authors=Kamil…   0B        buildkit.dockerfile.v0
    <missing>      2 weeks ago     /bin/sh -c #(nop)  CMD ["/bin/bash"]            0B
    <missing>      2 weeks ago     /bin/sh -c #(nop) ADD file:386e8095830c34a79…   87.7MB
    <missing>      2 weeks ago     /bin/sh -c #(nop)  LABEL org.opencontainers.…   0B
    <missing>      2 weeks ago     /bin/sh -c #(nop)  ARG LAUNCHPAD_BUILD_ARCH     0B
    <missing>      2 weeks ago     /bin/sh -c #(nop)  ARG RELEASE                  0B

## 4. Публікація в Docker Hub

Команда:

    docker login

Вивід:

    i Info → Using web-based login. To sign in with credentials on the command line, use 'docker login -u <username>'

    Your one-time device confirmation code is: QVFH-ZVGN
    Open this URL to authenticate: https://login.docker.com/activate?user_code=QVFH-ZVGN

    Press ENTER to open the URL in your browser, or Ctrl+C to cancel.

    Opening browser…

    WARNING! Your credentials are stored unencrypted in '/home/kamila/.docker/config.json'.
    Configure a credential helper to remove this warning. See
    https://docs.docker.com/go/credential-store/

    Login Succeeded

Команда:

    docker push kkkamillas/ubuntu-nginx:1.0

Вивід:

    The push refers to repository [docker.io/kkkamillas/ubuntu-nginx]
    b38740ac7642: Pushed
    45ea6013c727: Pushed
    44136fa355b3: Pushed
    973cd1c1109b: Mounted from library/ubuntu
    7fd20529b074: Pushed
    1.0: digest: sha256:132211d662661c77d6eb692421f6bd0b3e082bd74073aa26433453fd467c4cdd size: 855

Адреса в браузері:

    https://hub.docker.com/repositories/kkkamillas

Команда:

    docker stop kamila-web

Команда:

    docker rm kamila-web

Команда:

    docker rmi kamila/ubuntu-nginx:1.0 kkkamillas/ubuntu-nginx:1.0

Команда:

    docker pull kkkamillas/ubuntu-nginx:1.0

Вивід:

    1.0: Pulling from kkkamillas/ubuntu-nginx
    7fd20529b074: Pull complete
    973cd1c1109b: Already exists
    45ea6013c727: Pull complete
    44136fa355b3: Download complete
    b38740ac7642: Download complete
    Digest: sha256:132211d662661c77d6eb692421f6bd0b3e082bd74073aa26433453fd467c4cdd
    Status: Downloaded newer image for kkkamillas/ubuntu-nginx:1.0
    docker.io/kkkamillas/ubuntu-nginx:1.0

## 5. Другий образ на основі власного

Команда:

    docker build -t kkkamillas/ubuntu-nginx:1.1 page/

Вивід:

    [+] Building 4.8s (7/7) FINISHED
     => [internal] load build definition from Dockerfile
     => => transferring dockerfile: 156B
     => [internal] load metadata for docker.io/kkkamillas/ubuntu-nginx:1.0
     => [internal] load .dockerignore
     => => transferring context: 2B
     => [internal] load build context
     => => transferring context: 466B
     => [1/2] FROM docker.io/kkkamillas/ubuntu-nginx:1.0@sha256:132211d662661c77d6eb692421f6bd0b3e082bd74073aa26433453fd467c4cdd
     => => resolve docker.io/kkkamillas/ubuntu-nginx:1.0@sha256:132211d662661c77d6eb692421f6bd0b3e082bd74073aa26433453fd467c4cdd
     => [2/2] COPY index.html /var/www/html/index.html
     => exporting to image
     => => exporting layers
     => => exporting manifest sha256:6126d656d6ebb04e6853d855d3fbac6bdc24c03f3ac746a046d71f2ef9bff4a8
     => => exporting config sha256:8383144515793383c610c857defa238653049ff37c17a08b20a2f84ee83ae060
     => => exporting attestation manifest sha256:2a9d492b0933bdfa5652c51cfaae4d3afa9354d44a82c96292a6e54ac171a6f3
     => => exporting manifest list sha256:0c42c1637f48f64a83cd2265b359881f020e58fbb21af09b8592bb7a42d54a1c
     => => naming to docker.io/kkkamillas/ubuntu-nginx:1.1
     => => unpacking to docker.io/kkkamillas/ubuntu-nginx:1.1

Команда:

    docker run -d -p 8080:80 --name kamila-page kkkamillas/ubuntu-nginx:1.1

Вивід:

    b9666c18f6c9791bc22953fa7bff8e802e20d88ced6a4c4c5a9b3dbcc6118938

Команда:

    curl -i http://localhost:8080

Вивід:

    HTTP/1.1 200 OK
    Server: nginx/1.24.0 (Ubuntu)
    Date: Wed, 30 Dec 2026 00:12:26 GMT
    Content-Type: text/html
    Content-Length: 427
    Last-Modified: Wed, 30 Dec 2026 00:10:45 GMT
    Connection: keep-alive
    ETag: "6b344c05-1ab"
    Accept-Ranges: bytes

    <!doctype html>
    <html lang="uk">
    <head>
      <meta charset="utf-8">
      <title>Lab 3 v1.1 — Каміла Горб</title>
    </head>
    <body>
      <h1>Системи віртуалізації та контейнеризації</h1>
      <h2>Лабораторна робота №3</h2>
      <p>Студентка: Каміла Горб</p>
      <p>Група: 6.F2.25-ps-c2</p>
      <p>Варіант: 1 (ubuntu:24.04 + nginx)</p>
    </body>
    </html>

Команда:

    docker images

Вивід:

    IMAGE                         ID             DISK USAGE   CONTENT SIZE   EXTRA
    kkkamillas/ubuntu-nginx:1.0   132211d66266        127MB         32.3MB
    kkkamillas/ubuntu-nginx:1.1   0c42c1637f48        127MB         32.3MB    U

## 6. Публікація та перевірка в AWS ECR

Команда:

    AWS_REGION="us-east-1"

Команда:

    LAB_ECR_REPOSITORY="lab3-kamila-ubuntu-nginx"

Команда:

    LAB_AWS_ACCOUNT_ID="$(aws sts get-caller-identity --query Account --output text)"

Команда:

    LAB_ECR_REGISTRY="${LAB_AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com"

Команда:

    LAB_ECR_IMAGE="${LAB_ECR_REGISTRY}/${LAB_ECR_REPOSITORY}:1.1"

Команда:

    aws ecr create-repository --region "$AWS_REGION" --repository-name "$LAB_ECR_REPOSITORY"

Вивід:

    {
        "repository": {
            "repositoryArn": "arn:aws:ecr:us-east-1:611874127229:repository/lab3-kamila-ubuntu-nginx",
            "registryId": "611874127229",
            "repositoryName": "lab3-kamila-ubuntu-nginx",
            "repositoryUri": "611874127229.dkr.ecr.us-east-1.amazonaws.com/lab3-kamila-ubuntu-nginx",
            "createdAt": "2026-12-30T02:24:25.647000+02:00",
            "imageTagMutability": "MUTABLE",
            "imageScanningConfiguration": {
                "scanOnPush": false
            },
            "encryptionConfiguration": {
                "encryptionType": "AES256"
            }
        }
    }

Команда:

    aws ecr describe-repositories --region "$AWS_REGION" --repository-name "$LAB_ECR_REPOSITORY"

Вивід:

    {
        "repositories": [
            {
                "repositoryArn": "arn:aws:ecr:us-east-1:611874127229:repository/lab3-kamila-ubuntu-nginx",
                "registryId": "611874127229",
                "repositoryName": "lab3-kamila-ubuntu-nginx",
                "repositoryUri": "611874127229.dkr.ecr.us-east-1.amazonaws.com/lab3-kamila-ubuntu-nginx",
                "createdAt": "2026-12-30T02:24:25.647000+02:00",
                "imageTagMutability": "MUTABLE",
                "imageScanningConfiguration": {
                    "scanOnPush": false
                },
                "encryptionConfiguration": {
                    "encryptionType": "AES256"
                }
            }
        ]
    }

Команда:

    aws ecr get-login-password --region "$AWS_REGION" | docker login --username AWS --password-stdin "$LAB_ECR_REGISTRY"

Вивід:

    WARNING! Your credentials are stored unencrypted in '/home/kamila/.docker/config.json'.
    Configure a credential helper to remove this warning. See
    https://docs.docker.com/go/credential-store/

    Login Succeeded

Команда:

    docker tag kkkamillas/ubuntu-nginx:1.1 "$LAB_ECR_IMAGE"

Команда:

    docker push "$LAB_ECR_IMAGE"

Вивід:

    The push refers to repository [611874127229.dkr.ecr.us-east-1.amazonaws.com/lab3-kamila-ubuntu-nginx]
    45ea6013c727: Pushed
    16791e43408b: Pushed
    44136fa355b3: Pushed
    973cd1c1109b: Pushed
    d54101b0fa1c: Pushed
    7fd20529b074: Pushed
    1.1: digest: sha256:0c42c1637f48f64a83cd2265b359881f020e58fbb21af09b8592bb7a42d54a1c size: 856

Команда:

    aws ecr describe-images \
      --region "$AWS_REGION" \
      --repository-name "$LAB_ECR_REPOSITORY" \
      --image-ids imageTag=1.1 \
      --query 'imageDetails[0].{Tag:imageTags,Digest:imageDigest}'

Вивід:

    {
        "Tag": [
            "1.1"
        ],
        "Digest": "sha256:0c42c1637f48f64a83cd2265b359881f020e58fbb21af09b8592bb7a42d54a1c"
    }

Адреса в браузері:

    https://us-east-1.console.aws.amazon.com/ecr/repositories/private/611874127229/lab3-kamila-ubuntu-nginx/_/details?region=us-east-1

Команда:

    docker rmi "$LAB_ECR_IMAGE"

Вивід:

    Untagged: 611874127229.dkr.ecr.us-east-1.amazonaws.com/lab3-kamila-ubuntu-nginx:1.1

Команда:

    docker pull "$LAB_ECR_IMAGE"

Вивід:

    1.1: Pulling from lab3-kamila-ubuntu-nginx
    Digest: sha256:0c42c1637f48f64a83cd2265b359881f020e58fbb21af09b8592bb7a42d54a1c
    Status: Downloaded newer image for 611874127229.dkr.ecr.us-east-1.amazonaws.com/lab3-kamila-ubuntu-nginx:1.1
    611874127229.dkr.ecr.us-east-1.amazonaws.com/lab3-kamila-ubuntu-nginx:1.1

Команда:

    docker image inspect "$LAB_ECR_IMAGE" --format '{{json .RepoDigests}}'

Вивід:

    ["611874127229.dkr.ecr.us-east-1.amazonaws.com/lab3-kamila-ubuntu-nginx@sha256:0c42c1637f48f64a83cd2265b359881f020e58fbb21af09b8592bb7a42d54a1c","kkkamillas/ubuntu-nginx@sha256:0c42c1637f48f64a83cd2265b359881f020e58fbb21af09b8592bb7a42d54a1c"]

Команда:

    docker run -d -p 8081:80 --name kamila-ecr "$LAB_ECR_IMAGE"

Вивід:

    59b8e358d726552747e6325b909df9cabf08e72e32df6665e3db74dd1380b1b7

Команда:

    docker ps --filter name=kamila-ecr

Вивід:

    CONTAINER ID   IMAGE                                                                          COMMAND                  CREATED          STATUS          PORTS                                     NAMES
    59b8e358d726   611874127229.dkr.ecr.us-east-1.amazonaws.com/lab3-kamila-ubuntu-nginx:1.1   "nginx -g 'daemon of…"   13 seconds ago   Up 12 seconds   0.0.0.0:8081->80/tcp, [::]:8081->80/tcp   kamila-ecr

Команда:

    curl -i http://localhost:8081

Вивід:

    HTTP/1.1 200 OK
    Server: nginx/1.24.0 (Ubuntu)
    Date: Wed, 30 Dec 2026 00:38:02 GMT
    Content-Type: text/html
    Content-Length: 427
    Last-Modified: Wed, 30 Dec 2026 00:10:45 GMT
    Connection: keep-alive
    ETag: "6b344c05-1ab"
    Accept-Ranges: bytes

    <!doctype html>
    <html lang="uk">
    <head>
      <meta charset="utf-8">
      <title>Lab 3 v1.1 — Каміла Горб</title>
    </head>
    <body>
      <h1>Системи віртуалізації та контейнеризації</h1>
      <h2>Лабораторна робота №3</h2>
      <p>Студентка: Каміла Горб</p>
      <p>Група: 6.F2.25-ps-c2</p>
      <p>Варіант: 1 (ubuntu:24.04 + nginx)</p>
    </body>
    </html>


## 7. Завершення роботи з ресурсами

Команда:

    docker stop kamila-page kamila-ecr

Вивід:

    kamila-page
    kamila-ecr

Команда:

    docker rm kamila-page kamila-ecr

Вивід:

    kamila-page
    kamila-ecr

Команда:

    docker ps -a

Вивід:

    CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES

Команда:

    docker rmi "$LAB_ECR_IMAGE"

Вивід:

    Untagged: 611874127229.dkr.ecr.us-east-1.amazonaws.com/lab3-kamila-ubuntu-nginx:1.1

Команда:

    docker rmi kkkamillas/ubuntu-nginx:1.1 kkkamillas/ubuntu-nginx:1.0

Вивід:

    Untagged: kkkamillas/ubuntu-nginx:1.1
    Deleted: sha256:0c42c1637f48f64a83cd2265b359881f020e58fbb21af09b8592bb7a42d54a1c
    Untagged: kkkamillas/ubuntu-nginx:1.0
    Deleted: sha256:132211d662661c77d6eb692421f6bd0b3e082bd74073aa26433453fd467c4cdd

Команда:

    docker images

Вивід:

    IMAGE   ID             DISK USAGE   CONTENT SIZE   EXTRA

Команда:

    docker logout "$LAB_ECR_REGISTRY"

Вивід:

    Removing login credentials for 611874127229.dkr.ecr.us-east-1.amazonaws.com
