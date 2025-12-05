# GRE Vocab Synonym Lists 

I think learning similar words together is a great way to retain the information. 

## How to Run the project 
```bash 
git clone -b gui repo_url grewords 
``` 
Go to the project directory 
```bash 
cd grewords 
``` 

### Create & Activate Virtual Environment (I prefer  uv, use whatever you like) 

Install if you don't have it
```bash 
  pip install uv 
``` 

Create a virtual environment 
```bash 
uv venv vocabenv
``` 

### Windows (CMD) 

```bash 
 vocabenv\Scripts\activate
``` 

### Linux / macOS 

```bash 
source vocabenv/bin/activate 
``` 

## Install Dependencies 
```bash 
uv pip install -r requirements.txt 
``` 

## Run Project 
```bash 
python main.py 
``` 

## License 

[MIT](https://choosealicense.com/licenses/mit/) 