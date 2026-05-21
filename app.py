from flask import Flask

# Create the Flask application
app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>My Flask App</title>
        </head>
        <body>
            <h1>Hello World!</h1>
            <p>Welcome to my first Flask web application.</p>
        </body>
    </html>
    """

# About route
@app.route("/about")
def about():
    return """
    <html>
        <head>
            <title>About Page</title>
        </head>
        <body>
            <h1>About Page</h1>
            <p>This is the About page of my Flask app.</p>
        </body>
    </html>
    """

# Run the application
if __name__ == "__main__":
    app.run(debug=True)