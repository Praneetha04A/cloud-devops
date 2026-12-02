pipeline {

    agent any

    environment {
        APP_NAME = 'cloud-native-api'
        DOCKER_IMAGE = 'cloud-native-api'
        DOCKER_TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest -v
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                    -t ${DOCKER_IMAGE}:${DOCKER_TAG} \
                    -t ${DOCKER_IMAGE}:latest .
                '''
            }
        }

        stage('Container Verification') {
            steps {
                sh '''
                    docker run -d \
                    --name cloud-api-test \
                    -p 8001:8000 \
                    ${DOCKER_IMAGE}:${DOCKER_TAG}

                    sleep 5

                    curl --fail http://localhost:8001/health

                    docker rm -f cloud-api-test
                '''
            }
        }

        stage('Deployment') {
            when {
                branch 'main'
            }

            steps {
                echo 'Deploy using the configured deployment environment'

                sh '''
                    echo "Image built: ${DOCKER_IMAGE}:${DOCKER_TAG}"
                '''
            }
        }
    }

    post {

        success {
            echo 'CI/CD pipeline completed successfully.'
        }

        failure {
            echo 'CI/CD pipeline failed. Check the build logs.'
        }

        always {
            sh 'docker image prune -f || true'
            cleanWs()
        }
    }
}
