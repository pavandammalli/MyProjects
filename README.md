# Expense Management System

This project is an expense management system

##  Project Structure

- **frontend/**: Contains UI using streamlit
- **backend/**: Contains backend code using FastAPI
- **tests/**: Contains testcases
- **requirements.txt**: Contains list of python packages
- **README.md**: Provides overview of the project

**Setup Instructions**

1. **Clone the repository**:
    ```bash
    git clone https://github.com/pavandammalli/expense-management-system
    cd expense-management-system
    ```
2. **Install dependencies**
   ```
   pip install -r requirments.txt
      ```
3. **Run the FastAPI server**
    ```
    uvicorn server.server.app --reload
    ```
4. **Run the streamlit aoo**
    ```
    streamlit run frontend/app.py
    ```