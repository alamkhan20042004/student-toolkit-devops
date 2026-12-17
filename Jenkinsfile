
pipeline {
    agent any

    options {
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
        timestamps()
    }

    triggers {
        pollSCM('H/5 * * * *')
    }

    environment {
        DOCKERHUB_USERNAME = 'habibalam2004'
        IMAGE_NAME = 'habibalam2004/student-toolkit'
        BUILD_TAG_ID = "jenkins-${env.BUILD_NUMBER}"
    }

    stages {

        stage('Source Code Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Dependency Installation') {
            steps {
                sh 'docker build -t student-toolkit-ci:$BUILD_NUMBER -f jenkins/ci.Dockerfile .'
            }
        }

        stage('Build') {
            steps {
                sh 'docker run --rm student-toolkit-ci:$BUILD_NUMBER python -m compileall -q app.py calculations.py'
            }
        }

        stage('Testing') {
            steps {
                sh 'docker run --rm student-toolkit-ci:$BUILD_NUMBER python -m unittest discover -v'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build --build-arg BUILD_ID="$BUILD_TAG_ID" -t "$IMAGE_NAME:$BUILD_TAG_ID" .'
            }
        }

        stage('Image Publishing') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DH_USER',
                        passwordVariable: 'DH_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x
                        export DOCKER_CONFIG=$(mktemp -d)
                        trap 'rm -rf "$DOCKER_CONFIG"' EXIT

                        test "$DH_USER" = "$DOCKERHUB_USERNAME"

                        printf '%s' "$DH_TOKEN" | docker login -u "$DH_USER" --password-stdin

                        docker push "$IMAGE_NAME:$BUILD_TAG_ID"
                    '''
                }
            }
        }

        stage('Deployment to Azure VM') {
            steps {
                sh '''
                    docker pull "$IMAGE_NAME:$BUILD_TAG_ID"

                    if docker container inspect student-toolkit >/dev/null 2>&1; then
                        docker rm -f student-toolkit
                    fi

                    docker run -d --name student-toolkit --restart unless-stopped -p 80:8000 "$IMAGE_NAME:$BUILD_TAG_ID"

                    docker ps
                '''
            }
        }

        stage('Verification') {
            steps {
                sh '''
                    for i in $(seq 1 15); do
                        if docker exec -e EXPECTED_BUILD="$BUILD_TAG_ID" student-toolkit python -c 'import os,json,urllib.request; d=json.load(urllib.request.urlopen("http://127.0.0.1:8000/health",timeout=5)); print(d); assert d["status"]=="ok" and d["build"]==os.environ["EXPECTED_BUILD"]'; then
                            echo "Deployment verified successfully!"
                            exit 0
                        fi

                        sleep 5
                    done

                    docker logs student-toolkit
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline Completed Successfully!'
            echo 'Application URL: http://85.211.198.115'
        }

        failure {
            echo 'Pipeline Failed. Check Console Output.'
        }

        always {
            sh 'docker image rm student-toolkit-ci:$BUILD_NUMBER || true'
        }
    }
}
