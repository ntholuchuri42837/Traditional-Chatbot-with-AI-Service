
"""Connecting to Azure Text Analytics service using credentials and endpoint to send multiple texts for sentiment evaluation.
Processing the returned results by printing sentiment labels and confidence scores for each document to provide insight on text emotions.
"""


import os
from azure.core.credentials import AzureKeyCredential
from azure.ai.textanalytics import TextAnalyticsClient

# Defining configuration for bot and Azure service
class DefaultConfig:
    # Setting port number for bot
    PORT = 3978
    # Getting app ID from environment
    APP_ID = os.environ.get("MicrosoftAppId", "")  
    # Getting app password from environment
    APP_PASSWORD = os.environ.get("MicrosoftAppPassword", "")  
    # Setting endpoint URL for Azure service
    ENDPOINT_URI = "https://t6service.cognitiveservices.azure.com/"  
    # Setting API key directly
    API_KEY = "2l6M3v6B6eqTERBbVGbc1jq5Wg6xmIrSj9UZfYckh2tiSH2WPV0SJQQJ99CEACYeBjFXJ3w3AAAaACOGaJ3D" 
    # Printing endpoint URL
    print(f"ENDPOINT_URI = {ENDPOINT_URI}") 

# Loading configuration settings
CONFIG = DefaultConfig()

# Checking if API key exists
if not CONFIG.API_KEY:
    # Printing message if API key is missing
    print("API_KEY not found! Please set the environment variable for MicrosoftAPIKey.")
else:
    # Creating Azure credential using API key
    credential = AzureKeyCredential(CONFIG.API_KEY)  
    # Storing endpoint URI
    endpointURI = CONFIG.ENDPOINT_URI 

    # Creating Text Analytics client using endpoint and credential
    text_analytics_client = TextAnalyticsClient(endpoint=endpointURI, credential=credential) 

    # Defining function for analyzing sentiment of texts
    def analyze_sentiment(texts):
        try:
            # Sending texts to Azure for sentiment analysis
            response = text_analytics_client.analyze_sentiment(texts)  
            
            # Looping through each document result
            for idx, document in enumerate(response):  
                # Printing document number
                print(f"Document {idx + 1}:")  
                # Printing sentiment result
                print(f"Sentiment: {document.sentiment}")  
                # Printing confidence scores for positive, neutral, negative
                print(f"Confidence Scores: Positive={document.confidence_scores.positive}, Neutral={document.confidence_scores.neutral}, Negative={document.confidence_scores.negative}")  
                # Adding empty line for readability
                print()  
        except Exception as e:  
            # Printing error if occurs
            print(f"Error occurred: {e}")

    # Defining new example texts for analysis
    texts = [
        "I love the new design of the website",
        "The application keeps crashing and is frustrating",
        "Customer support was helpful and resolved my issue quickly"
    ] 
    # Calling sentiment analysis function
    analyze_sentiment(texts)