# 🚀 AI Blog Generator using AWS Bedrock, Lambda & API Gateway
- Generate blogs automatically using Llama 3 on Amazon Bedrock, triggered through AWS Lambda and exposed via API Gateway. The blog content is saved in Amazon S3 for later use.
---
## 🧠 Architecture Overview
```
Client (POST request)
        ↓
API Gateway (HTTP endpoint)
        ↓
AWS Lambda (runs Python code)
        ↓
Amazon Bedrock (LLaMA 3 model generates blog)
        ↓
Lambda receives model output
        ↓
S3 Bucket (blog stored as .txt file)
        ↓
Client receives success message
```
---
## ⭐ Features
- ✔ Generate 200+ word blog using Bedrock LLaMA model
- ✔ Fully serverless architecture
- ✔ Automatic save to S3 
- ✔ Public POST API using API Gateway
- ✔ Clean, simple Python code
---
## 🛠️ Technologies Used
- AWS Lambda – compute
- Amazon Bedrock – LLaMA 3 LLM
- Amazon S3 – storage
- API Gateway – exposes REST endpoint
- Python (boto3)
---
## 📦 Project Workflow
- 1️⃣ User sends API request
 Example POST request body:
```json
{
  "blog_topic": "Artificial intelligence in Education"
}
```
- 2️⃣ API Gateway triggers Lambda
Lambda receives the above JSON and sends the prompt to Bedrock.

- 3️⃣ Bedrock generates the blog
- 4️⃣ Lambda saves generated blog to S3
Example:
```
blog_output/140912.txt
```
- 5️⃣ Lambda returns success message
```json
{
  "message": "Blog Generation Completed"
}
```
