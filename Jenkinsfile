pipeline{
  agent any
  environment {
        PYTHONPATH = "${WORKSPACE}"
    }
  stages{
    stage('install dependencies'){
          steps{
            sh'''
            python3 -m venv venv
            . venv/bin/activate
            pip install "pytest>=8.0,<10.0" \
                        "build>=1.2,<2.0" \
                        "Flask"
            '''
          }
    }
    stage('testing'){
      steps{
        sh '''
        . venv/bin/activate
        pytest
        '''
      }
    }
    stage('build'){
      steps{
        sh '''
        . venv/bin/activate
        python -m build
        '''
      }
    }
    stage('artifacts'){
      steps{
        archiveArtifacts artifacts:'dist/*',
          fingerprint:true
      }
    }
    stage('docker build'){
      steps{
        sh 'docker build -t pyimg:v1.0 .'
      }
    }
    stage('docker run'){
      steps{
        sh '''docker stop pycont || true
              docker rm -f pycont || true
              docker run -d --name pycont -p 8082:80 pyimg:v1.0 
        '''
      }
    }
  }
}
