pipeline {
    agent {
        docker {
            image 'ubuntu:22.04'          // pulled from Docker Hub if not present
            args  '-u root'               // optional: run as root to install packages
        }
    }

    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Install tools') {
            steps {
                sh 'apt-get update && apt-get install -y curl git python3'
            }
        }
        stage('Run scripts') {
            steps {
                sh './scripts/build.sh'
                sh './scripts/test.sh'
            }
        }
    }

    post {
        always { cleanWs() }
    }
}
