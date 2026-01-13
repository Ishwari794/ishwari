import google.generativeai as genai
genai.configure (api_key = "AIzaSyDwukPf-dDf1UdlxQm0M8VJTFfjtPtPVJs")

for m in genai.list_models():
    print(m.name)