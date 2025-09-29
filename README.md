# Movie Recommendation Project

This project recommends movies based on your preferences (Available time in the evening).

## Prerequisites

Before you begin, ensure you have met the following requirements:

*   You have installed Python 3.x.
*   You have a [TMDb (The Movie Database)](https://www.themoviedb.org/) account.

## Getting Started

To get started, follow these steps:

1.  **Get a TMDb API Key:**
    *   Create an account on [themoviedb.org](https://www.themoviedb.org/signup).
    *   Once you're logged in, go to your account **Settings**.
    *   Click on the **API** tab from the left sidebar.
    *   Click on **Create** or **Request an API Key** and fill out the required information.
    *   Your API key will be generated. Copy this key.

2.  **Install Dependencies:**
    *   This project uses the `python-dotenv` package to manage environment variables. Install it by running the following command in your terminal:
        ```bash
        pip install python-dotenv
        ```

3.  **Set Up Environment Variables:**
    *   In the root directory of the project, create a new file named `.env`.
    *   Open the `.env` file and add the following line, replacing `your_api_key` with the key you obtained from TMDb:
        ```
        TMDB_API_KEY="your_api_key"
        ```

## Running the Application

Now you are ready to run the application. Execute the following command in your terminal:

```bash
python main.py
```
