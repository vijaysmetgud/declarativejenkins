pipeline {
    agent {
        kubernetes {
            yaml '''
apiVersion: v1
kind: Pod
spec:
  containers:
  - name: python
    image: python:3.12-slim
    command: ["sleep"]
    args: ["infinity"]
'''
            defaultContainer 'python'
        }
    }

    stages {
        stage('Hello') {
            steps { sh 'python scripts/hello.py' }
        }
        stage('System info') {
            steps { sh 'python scripts/sysinfo.py' }
        }
        stage('FizzBuzz') {
            steps { sh 'python scripts/fizzbuzz.py' }
        }
    }
}
