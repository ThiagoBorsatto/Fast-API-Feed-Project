# Run the API local server in Uvicorn
# "app.app:app" - We calling or app function on the app folder
# host and port for the local server
# reload=True any change on the code restaurant de local server

import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.app:app", host="0.0.0.0", port=8000, reload=True)