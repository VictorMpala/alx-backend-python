# Python Generators Project

This project demonstrates the use of Python generators for efficient data processing with a MySQL database. It includes several modules that showcase different generator patterns for working with large datasets.

## Project Structure

- `seed.py`: Script to set up the database, create tables, and seed data from a CSV file.
- `0-stream_users.py`: Implements a generator to stream users one by one from the database.
- `1-batch_processing.py`: Demonstrates batch processing of users with filtering.
- `2-lazy_paginate.py`: Implements lazy loading pagination using generators.
- `4-stream_ages.py`: Calculates the average age of users using a memory-efficient generator approach.

## Setup

1. Make sure you have MySQL installed and running locally.
2. Install the required dependencies:
   ```bash
   pip install mysql-connector-python
   ```

3. Set up your database credentials as environment variables or modify the connection parameters in the scripts:
   ```bash
   export DB_USER=your_username
   export DB_PASSWORD=your_password
   ```

4. Run the seed script to set up the database and load the data:
   ```bash
   python3 seed.py
   ```

## Usage

### Stream Users
```bash
python3 0-stream_users.py
```

### Process Users in Batches
```bash
python3 1-batch_processing.py
```

### Lazy Pagination
```bash
python3 2-lazy_paginate.py
```

### Calculate Average Age
```bash
python3 4-stream_ages.py
```

## Requirements

- Python 3.6+
- MySQL 5.7+
- mysql-connector-python
