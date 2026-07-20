pipeline {
    agent any
    stages {
       stage('Checkout') {
          steps {
             echo 'Checking out develop branch'
          }
       }
       stage('Build Docker Image') {
          steps {
             sh 'sudo docker build -t ecommerce-frontend:dev ./frontend'
          }
       }
       stage('Stop Old Container') {
          steps {
             sh 'sudo docker stop ecommerce-frontend || true'
          }
       }
      stage('Remove Old Container'){
         steps {
            sh 'sudo docker rm ecommerce-frontend || true'
         }
      }
     stage('Deploy to DEV') {
        steps {
           sh 'sudo docker run -d --name ecommerce-frontend -p 80:80 ecommerce-frontend:dev'
        }
     }
     stage('Verify Deployement') {
        steps {
           sh 'sudo docker ps'
        }
     }
  }
}
