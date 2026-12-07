conda create -n lanagent python=3.12 -y

conda activate lanagent

pip install -r requirements.txt

streamlit run app.py