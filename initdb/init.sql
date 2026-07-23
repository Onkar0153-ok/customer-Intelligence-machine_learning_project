CREATE TABLE IF NOT EXISTS prediction_history (

    id SERIAL PRIMARY KEY,

    age INT,

    income FLOAT,

    total_spending INT,

    total_purchases INT,

    children INT,

    cluster INT,

    segment VARCHAR(100),

    prediction_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);