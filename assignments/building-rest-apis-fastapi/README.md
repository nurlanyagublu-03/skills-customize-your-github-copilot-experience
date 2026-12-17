# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI to practice creating routes, validating request data, and performing CRUD operations on in-memory data.

## 📝 Tasks

### 🛠️ Set Up the FastAPI Application

#### Description
Create a FastAPI application and add a welcome route that confirms the API is running.

#### Requirements
Completed program should:

- Import and create a `FastAPI` application
- Define a `GET /` route that returns a JSON welcome message
- Run locally with `uvicorn starter-code:app --reload`


### 🛠️ Define a Book Model

#### Description
Create a Pydantic model that describes a book and validates the data sent to the API.

#### Requirements
Completed program should:

- Define a `Book` model with `title`, `author`, and `year` fields
- Use appropriate Python types for every field
- Restrict `year` to a valid year range


### 🛠️ Create and List Books

#### Description
Add routes that allow the API to store a new book and return all books.

#### Requirements
Completed program should:

- Define `POST /books` to create and return a book
- Generate a unique integer `id` for each new book
- Define `GET /books` to return all books
- Use an in-memory list or dictionary for storage


### 🛠️ Retrieve, Update, and Delete a Book

#### Description
Complete the API by adding routes that manage one book at a time.

#### Requirements
Completed program should:

- Define `GET /books/{book_id}` and return `404` when the book is not found
- Define `PUT /books/{book_id}` to replace an existing book's details
- Define `DELETE /books/{book_id}` to remove an existing book
- Return `404` for update and delete requests that use an unknown book ID
