# CS2520 Final Project
## Machine Learning

## Getting Started
1. Clone this repository `git clone https://github.com/aehcipher/cs2520-finalProject`

2. Download the Medical Costs dataset, either directly from the [website](https://www.kaggle.com/datasets/waqi786/medical-costs), or by using the following curl command:

    `curl -L -o ./medical-costs.zip https://www.kaggle.com/api/v1/datasets/download/waqi786/medical-costs`

3. Extract the dataset, and save the .csv file as `medical_costs.csv`

4. Create a new python virtual environment using **Python 12**

5. Inside the virtual environment, do the following:  

    a. Install the python package `ipykernel`

    b. Install a Jupyter Kernel using the virtual environment by running the following command, replacing `<NAME>` with a name of your choosing:

    `ipython kernel install --user --name=<NAME>`

    c. Install the packages from the `requirements.txt`

    d. Install `pytorch` from [their website](https://pytorch.org/get-started/locally/)

## Running the Dashboard
1. Make sure you have created and entered the virtual environment. 
2. Simply run python(or python3) main.py or click the run button on the main.py file in your IDE.
3. Then visit url it prints in the terminal, it most likely be: http://0.0.0.0:8000

NOTE: When you visit the website the server will print 404 for GET "favicon.ico" request, this is because we don't have an icon image
## Team Members
| Name | Github Username |
| --- | --- |
| Alexander Haffty | aehcipher |
| Nick Gutridge | ngutridge |
| Jason Lin | Ancidia |
| Gabren Sysavath | gsysavath |



