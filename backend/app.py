import os
from flask import Flask
from supabase import create_client, Client
from postgrest import APIError
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

supabase: Client = create_client(
    os.environ.get("SUPABASE_URL"),
    os.environ.get("SUPABASE_PUBLISHABLE_KEY")

)

@app.route('/')
def index():
    try:
        response = supabase.table('events').select("*").execute()
    except APIError as error:
        return f'<p>Error loading events: {error.message}</p>'

    events = response.data

    html = '<h1>Events</h1><ul>'
    for event in events:
        html += f'<li>{event["title"]}</li>'
    html += '</ul>'

    return html

if __name__ == '__main__':
    app.run(debug=True)