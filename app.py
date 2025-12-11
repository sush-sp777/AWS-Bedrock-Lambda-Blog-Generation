import boto3
import json
from datetime import datetime

def blog_generate_using_bedrock(blogtopic:str)->str:
    prompt_template=f"""
    write a 200 words blog on the topic {blogtopic}
    """
    bedrock=boto3.client("bedrock-runtime",region_name="ap-south-1")
        
    messages=[
        {
            "role":"user",
            "content":[{"text":prompt_template}]
        }
    ]

    try:
        response=bedrock.converse(
            modelId="meta.llama3-8b-instruct-v1:0",
            messages=messages,
             inferenceConfig={
                "maxTokens": 700,
                "temperature": 0.7,
                "topP": 0.9
            }
        )
        blog_text = response["output"]["message"]["content"][0]["text"]
        return blog_text
    
    except Exception as e:
        print(f"Error generating the blog: {e}")
        return ""
    
def save_blog_to_s3(s3_key,s3_bucket,blog_text):
    s3=boto3.client('s3')
    try:
        s3.put_object(
            Bucket=s3_bucket,
            Key=s3_key,
            Body=blog_text,
            ContentType='text/plain'
        )
        print("Blog saved to s3 successfully")
    except Exception as e:
        print("Error saving blog to S3:", e)

def lambda_handler(event, context):
    # TODO implement
    event=json.loads(event['body'])
    blogtopic=event['blog_topic']

    blog_text=blog_generate_using_bedrock(blogtopic=blogtopic)

    if blog_text:
        current_time=datetime.now().strftime('%H%M%S')
        s3_key=f"blog_output/{current_time}.txt"
        s3_bucket="awsblogwithbedrock"

        save_blog_to_s3(s3_key,s3_bucket,blog_text)
    else:
        print("No blog was generated")
    
    return {
        "statusCode": 200,
        "body": json.dumps("Blog Generation Completed")
    }