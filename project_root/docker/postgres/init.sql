CREATE TABLE IF NOT EXISTS banking_data (
    id SERIAL PRIMARY KEY,
    import_id UUID NOT NULL,

    age INTEGER,
    job VARCHAR(50),
    marital VARCHAR(20),
    education VARCHAR(50),
    "default" VARCHAR(10),
    housing VARCHAR(10),
    loan VARCHAR(10),

    contact VARCHAR(20),
    month VARCHAR(10),
    day_of_week VARCHAR(10),

    duration INTEGER,
    campaign INTEGER,
    pdays INTEGER,
    previous INTEGER,
    poutcome VARCHAR(20),

    emp_var_rate NUMERIC(4,2),
    cons_price_idx NUMERIC(6,3),
    cons_conf_idx NUMERIC(4,1),
    euribor3m NUMERIC(4,2),
    nr_employed NUMERIC(6,1),

    y BOOLEAN,
    created_at TIMESTAMP DEFAULT now(),

    -- Hash usado para garantir idempotência da importação
    row_hash TEXT NOT NULL,

    CONSTRAINT uq_banking_data_row_hash UNIQUE (row_hash)
);
