pipeline{
  agent any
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
  }
}
