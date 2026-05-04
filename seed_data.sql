-- ======================================================
-- Seed Data for E‑commerce Application
-- ======================================================

-- ------------------------------------------------------
-- Users (2 users)
-- ------------------------------------------------------
INSERT INTO users (username) VALUES ('alice'), ('bob');

-- ------------------------------------------------------
-- Products (30 electronics items with placeholder images)
-- ------------------------------------------------------
INSERT INTO products (name, description, price, rating, image_url) VALUES
('Wireless Mouse', 'Ergonomic wireless mouse with USB receiver.', 19.99, 4.5, 'https://picsum.photos/seed/1/400/300'),
('Bluetooth Speaker', 'Portable Bluetooth speaker with deep bass.', 49.99, 4.2, 'https://picsum.photos/seed/2/400/300'),
('USB-C Hub', '7‑in‑1 USB‑C hub with HDMI, USB, and SD card slots.', 39.99, 4.7, 'https://picsum.photos/seed/3/400/300'),
('Noise‑Cancelling Headphones', 'Over‑ear headphones with active noise cancellation.', 129.99, 4.6, 'https://picsum.photos/seed/4/400/300'),
('Smartphone Tripod', 'Flexible tripod for smartphones and action cameras.', 14.99, 4.3, 'https://picsum.photos/seed/5/400/300'),
('LED Desk Lamp', 'Adjustable LED lamp with USB charging port.', 24.99, 4.4, 'https://picsum.photos/seed/6/400/300'),
('External Hard Drive 1TB', 'Portable 1TB USB‑3.0 external hard drive.', 59.99, 4.5, 'https://picsum.photos/seed/7/400/300'),
('Gaming Keyboard', 'Mechanical gaming keyboard with RGB lighting.', 79.99, 4.8, 'https://picsum.photos/seed/8/400/300'),
('4K Monitor', '27‑inch 4K IPS monitor with HDR support.', 329.99, 4.6, 'https://picsum.photos/seed/9/400/300'),
('Wireless Charger', 'Fast wireless charger compatible with Qi devices.', 29.99, 4.2, 'https://picsum.photos/seed/10/400/300'),
('Action Camera', 'Waterproof 4K action camera with wide‑angle lens.', 199.99, 4.4, 'https://picsum.photos/seed/11/400/300'),
('Smartwatch', 'Fitness smartwatch with heart‑rate monitoring.', 149.99, 4.3, 'https://picsum.photos/seed/12/400/300'),
('Bluetooth Earbuds', 'True wireless earbuds with noise isolation.', 59.99, 4.5, 'https://picsum.photos/seed/13/400/300'),
('Portable SSD 500GB', 'High‑speed 500GB NVMe portable SSD.', 89.99, 4.7, 'https://picsum.photos/seed/14/400/300'),
('VR Headset', 'Standalone VR headset with 6DoF tracking.', 399.99, 4.2, 'https://picsum.photos/seed/15/400/300'),
('Digital Photo Frame', '10‑inch Wi‑Fi digital photo frame.', 79.99, 4.1, 'https://picsum.photos/seed/16/400/300'),
('Smart Light Bulb', 'Wi‑Fi enabled LED bulb with color temperature control.', 19.99, 4.4, 'https://picsum.photos/seed/17/400/300'),
('Wireless Gaming Mouse', 'High‑precision laser gaming mouse with programmable buttons.', 49.99, 4.6, 'https://picsum.photos/seed/18/400/300'),
('Laptop Stand', 'Aluminum ergonomic laptop stand with cooling fans.', 34.99, 4.3, 'https://picsum.photos/seed/19/400/300'),
('USB Flash Drive 128GB', 'High‑capacity USB‑3.2 flash drive.', 24.99, 4.5, 'https://picsum.photos/seed/20/400/300'),
('Bluetooth Keyboard', 'Slim Bluetooth keyboard with rechargeable battery.', 39.99, 4.2, 'https://picsum.photos/seed/21/400/300'),
('Smart Plug', 'Wi‑Fi smart plug for remote appliance control.', 14.99, 4.3, 'https://picsum.photos/seed/22/400/300'),
('Home Security Camera', 'Indoor 1080p security camera with motion detection.', 59.99, 4.4, 'https://picsum.photos/seed/23/400/300'),
('Portable Projector', 'Mini pico projector with HDMI input.', 149.99, 4.1, 'https://picsum.photos/seed/24/400/300'),
('Wireless Earphones', 'Neckband style wireless earphones with mic.', 29.99, 4.2, 'https://picsum.photos/seed/25/400/300'),
('Gaming Chair', 'Ergonomic office chair designed for gamers.', 199.99, 4.5, 'https://picsum.photos/seed/26/400/300'),
('External DVD Drive', 'USB 3.0 external DVD writer.', 34.99, 4.0, 'https://picsum.photos/seed/27/400/300'),
('Smart Thermostat', 'Wi‑Fi thermostat with mobile app control.', 129.99, 4.6, 'https://picsum.photos/seed/28/400/300'),
('USB Power Bank 20,000mAh', 'High‑capacity power bank with fast charging.', 49.99, 4.4, 'https://picsum.photos/seed/29/400/300'),
('Digital Voice Recorder', 'Compact recorder with 24‑bit/96kHz audio.', 79.99, 4.2, 'https://picsum.photos/seed/30/400/300'),
('Electronic Drum Kit', 'Portable electronic drum set with multiple kits.', 299.99, 4.3, 'https://picsum.photos/seed/31/400/300');

-- ------------------------------------------------------
-- Orders (each user 2–3 orders)
-- ------------------------------------------------------
INSERT INTO orders (user_id, status, created_at) VALUES
(1, 'Processing', '2024-01-10 09:15:00'),
(1, 'Delivered',  '2024-02-05 14:30:00'),
(2, 'Cancelled',  '2024-01-20 11:45:00'),
(2, 'Delivered', '2024-02-12 10:20:00');

-- ------------------------------------------------------
-- Order Items (link orders to products)
-- ------------------------------------------------------
INSERT INTO order_items (order_id, product_id, quantity, price_at_purchase) VALUES
(1, 1, 2, 19.99),
(1, 4, 1, 129.99),
(2, 3, 1, 39.99),
(2, 5, 3, 14.99),
(3, 2, 1, 49.99),
(4, 6, 2, 24.99),
(4, 9, 1, 329.99);

-- ------------------------------------------------------
-- Feedback (reviews from users)
-- ------------------------------------------------------
INSERT INTO feedback (user_id, product_id, rating, comment, created_at) VALUES
(1, 1, 5, 'Excellent mouse, very responsive.', '2024-01-12 10:00:00'),
(1, 4, 4, 'Great sound but a bit pricey.', '2024-02-06 15:20:00'),
(2, 2, 5, 'Love the speaker, perfect for trips.', '2024-01-22 13:45:00'),
(2, 6, 3, 'Lamp is okay, but the USB port is slow.', '2024-02-13 09:10:00');