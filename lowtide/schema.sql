DROP TABLE IF EXISTS bookings;

CREATE TABLE bookings (
    booking_id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    description TEXT,
    room TEXT
);