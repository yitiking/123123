-- ============================================================
-- База данных: Учет стройматериалов (ТД «СтройМатериалы»)
-- СУБД: MySQL 8.0 (InnoDB, utf8mb4)
-- Назначение: учет товаров, складов, поставщиков и накладных
-- ============================================================

CREATE DATABASE IF NOT EXISTS building_materials
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE building_materials;

-- ------------------------------------------------------------
-- Таблица «Пользователи»
-- ------------------------------------------------------------
CREATE TABLE users (
  id          INT AUTO_INCREMENT PRIMARY KEY,
  login       VARCHAR(50)  NOT NULL UNIQUE,
  password    VARCHAR(255) NOT NULL,
  full_name   VARCHAR(100) NOT NULL,
  email       VARCHAR(100),
  role        ENUM('admin','manager','storekeeper') NOT NULL DEFAULT 'manager',
  created_at  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Таблица «Категории»
-- ------------------------------------------------------------
CREATE TABLE categories (
  id          INT AUTO_INCREMENT PRIMARY KEY,
  name        VARCHAR(100) NOT NULL UNIQUE,
  description VARCHAR(255)
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Таблица «Поставщики» (контрагенты)
-- ------------------------------------------------------------
CREATE TABLE suppliers (
  id             INT AUTO_INCREMENT PRIMARY KEY,
  name           VARCHAR(100) NOT NULL,
  inn            VARCHAR(12)  NOT NULL UNIQUE,
  contact_person VARCHAR(100),
  phone          VARCHAR(20),
  email          VARCHAR(100),
  address        VARCHAR(255)
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Таблица «Склады»
-- ------------------------------------------------------------
CREATE TABLE warehouses (
  id      INT AUTO_INCREMENT PRIMARY KEY,
  name    VARCHAR(100) NOT NULL UNIQUE,
  address VARCHAR(255) NOT NULL,
  phone   VARCHAR(20)
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Таблица «Товары» (стройматериалы)
-- ------------------------------------------------------------
CREATE TABLE products (
  id           INT AUTO_INCREMENT PRIMARY KEY,
  article      VARCHAR(30)  NOT NULL UNIQUE,
  name         VARCHAR(150) NOT NULL,
  category_id  INT          NOT NULL,
  unit         VARCHAR(10)  NOT NULL DEFAULT 'шт',
  price        DECIMAL(12,2) NOT NULL CHECK (price >= 0),
  min_quantity DECIMAL(12,2) NOT NULL DEFAULT 0,
  CONSTRAINT fk_products_category
    FOREIGN KEY (category_id) REFERENCES categories (id)
    ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

CREATE INDEX idx_products_name ON products (name);

-- ------------------------------------------------------------
-- Таблица «Остатки» (товар на складах)
-- ------------------------------------------------------------
CREATE TABLE stocks (
  id           INT AUTO_INCREMENT PRIMARY KEY,
  product_id   INT NOT NULL,
  warehouse_id INT NOT NULL,
  quantity     DECIMAL(12,2) NOT NULL DEFAULT 0 CHECK (quantity >= 0),
  CONSTRAINT uq_stock UNIQUE (product_id, warehouse_id),
  CONSTRAINT fk_stocks_product
    FOREIGN KEY (product_id)   REFERENCES products (id)
    ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_stocks_warehouse
    FOREIGN KEY (warehouse_id) REFERENCES warehouses (id)
    ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Таблица «Накладные»
-- ------------------------------------------------------------
CREATE TABLE invoices (
  id            INT AUTO_INCREMENT PRIMARY KEY,
  number        VARCHAR(20) NOT NULL UNIQUE,
  invoice_date  DATE        NOT NULL,
  invoice_type  ENUM('receipt','write_off') NOT NULL DEFAULT 'receipt',
  supplier_id   INT,
  warehouse_id  INT NOT NULL,
  user_id       INT NOT NULL,
  total_sum     DECIMAL(14,2) NOT NULL DEFAULT 0,
  CONSTRAINT fk_invoices_supplier
    FOREIGN KEY (supplier_id)  REFERENCES suppliers (id)
    ON UPDATE CASCADE ON DELETE SET NULL,
  CONSTRAINT fk_invoices_warehouse
    FOREIGN KEY (warehouse_id) REFERENCES warehouses (id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_invoices_user
    FOREIGN KEY (user_id)      REFERENCES users (id)
    ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

CREATE INDEX idx_invoices_date ON invoices (invoice_date);

-- ------------------------------------------------------------
-- Таблица «Позиции накладной»
-- ------------------------------------------------------------
CREATE TABLE invoice_items (
  id         INT AUTO_INCREMENT PRIMARY KEY,
  invoice_id INT NOT NULL,
  product_id INT NOT NULL,
  quantity   DECIMAL(12,2) NOT NULL CHECK (quantity > 0),
  price      DECIMAL(12,2) NOT NULL CHECK (price >= 0),
  CONSTRAINT fk_items_invoice
    FOREIGN KEY (invoice_id) REFERENCES invoices (id)
    ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_items_product
    FOREIGN KEY (product_id) REFERENCES products (id)
    ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- ============================================================
-- Заполнение базы данных контентом
-- ============================================================

INSERT INTO users (id, login, password, full_name, email, role) VALUES
(1, 'admin',    '$2y$10$hash_admin',    'Петров Пётр Петрович',   'admin@stroytorg.ru',    'admin'),
(2, 'manager1', '$2y$10$hash_manager1', 'Сидорова Мария Ивановна','manager1@stroytorg.ru', 'manager'),
(3, 'manager2', '$2y$10$hash_manager2', 'Кузнецов Алексей Юрьевич','manager2@stroytorg.ru','manager'),
(4, 'store1',   '$2y$10$hash_store1',   'Волков Дмитрий Сергеевич','store1@stroytorg.ru',  'storekeeper');

INSERT INTO categories (id, name, description) VALUES
(1, 'Цемент и сухие смеси',  'Цемент, штукатурные и кладочные смеси'),
(2, 'Кирпич и блоки',        'Кирпич керамический, газобетон, керамзитобетон'),
(3, 'Лес и пиломатериалы',   'Доска, брус, фанера, OSB'),
(4, 'Кровля и изоляция',     'Профнастил, металлочерепица, утеплители'),
(5, 'Гипсокартон и профили', 'ГКЛ, направляющие и стоечные профили'),
(6, 'Крепеж и метизы',       'Саморезы, дюбели, анкеры, гвозди');

INSERT INTO suppliers (id, name, inn, contact_person, phone, email, address) VALUES
(1, 'ООО «Цемент-Сервис»',      '6318123456', 'Новиков И. С.', '+7 (848) 255-10-10', 'sales@cement-service.ru',   'г. Самара, ул. Заводское шоссе, д. 7'),
(2, 'ООО «СтройТорг»',          '6318456789', 'Ершова О. А.', '+7 (848) 255-20-20', 'info@stroytorg.ru',        'г. Самара, ул. Промышленная, д. 22'),
(3, 'ИП Кузнецов А. В.',        '6318098765', 'Кузнецов А. В.','+7 (927) 112-33-44','kip@yandex.ru',            'г. Самара, ул. Мичурина, д. 45'),
(4, 'ООО «МеталлПром»',         '6318112233', 'Гаврилов С. Н.','+7 (848) 266-30-30', 'zakaz@metallprom.ru',      'г. Самара, ул. Победы, д. 132'),
(5, 'ООО «ЛесСнаб»',            '6318776655', 'Тимофеева Л. П.','+7 (848) 277-40-40','les@lesnab.ru',            'Самарская обл., с. Сухая Сосновка');

INSERT INTO warehouses (id, name, address, phone) VALUES
(1, 'Основной склад', 'г. Самара, ул. Промышленная, д. 22', '+7 (848) 255-20-21'),
(2, 'Склад №2 (магазин)', 'г. Самара, ул. Гагарина, д. 9',  '+7 (848) 255-30-31');

INSERT INTO products (id, article, name, category_id, unit, price, min_quantity) VALUES
(1,  'ЦМ-001', 'Цемент ЦЕМ I 42,5Н, мешок 50 кг',        1, 'мешок',  420.00, 100),
(2,  'ЦМ-002', 'Сухая смесь кладочная «Мастер», 25 кг',    1, 'мешок',  310.00,  50),
(3,  'ЦМ-003', 'Штукатурка гипсовая «Ротбанд», 30 кг',     1, 'мешок',  690.00,  40),
(4,  'КР-001', 'Кирпич керамический рядовой М-150',        2, 'шт',     19.50, 2000),
(5,  'КР-002', 'Блок газобетонный D400 600×250×375 мм',    2, 'шт',    108.00,  300),
(6,  'ЛС-001', 'Доска обрезная хвоя 25×150×6000 мм',       3, 'шт',    760.00,  150),
(7,  'ЛС-002', 'Брус строганный 50×50×3000 мм',           3, 'шт',    340.00,  200),
(8,  'ЛС-003', 'Фанера влагостойкая 1220×2440×12 мм',      3, 'лист',  1450.00,   80),
(9,  'КВ-001', 'Профнастил оцинкованный С8, 0,5 мм',        4, 'лист', 1120.00,  100),
(10, 'КВ-002', 'Утеплитель минеральная вата 50 мм, 8 м²',   4, 'упак',   980.00,   60),
(11, 'ГК-001', 'Гипсокартон влагостойкий 2500×1200×12,5 мм',5, 'лист',  620.00,  120),
(12, 'ГК-002', 'Профиль стоечный СД 60×27×3000 мм',        5, 'шт',    240.00,  250),
(13, 'МТ-001', 'Саморез по дереву 4,2×75 мм, 200 шт',      6, 'упак',  350.00,   70),
(14, 'МТ-002', 'Дюбель-гвоздь 8×60 мм, 100 шт',           6, 'упак',  290.00,   70),
(15, 'МТ-003', 'Анкер клиновой М10×100 мм',               6, 'шт',     55.00,  500);

INSERT INTO stocks (id, product_id, warehouse_id, quantity) VALUES
(1,  1, 1, 640), (2,  1, 2, 120), (3,  2, 1, 310), (4,  3, 1, 180),
(5,  4, 1, 8400),(6,  4, 2, 1500),(7,  5, 1, 950), (8,  6, 1, 420),
(9,  6, 2, 60),  (10, 7, 1, 380), (11, 8, 1, 140), (12, 9, 1, 260),
(13,10, 1, 95),  (14,11, 1, 300), (15,11,2, 80),  (16,12, 1, 510),
(17,13, 1, 55), (18,14, 1, 165), (19,15, 1, 1200),(20, 2, 2, 45);

INSERT INTO invoices (id, number, invoice_date, invoice_type, supplier_id, warehouse_id, user_id, total_sum) VALUES
(1, 'ПТ-0001', '2026-12-08', 'receipt',   1, 1, 1, 241000.00),
(2, 'ПТ-0002', '2026-12-09', 'receipt',   2, 1, 2, 161400.00),
(3, 'РН-0001', '2026-12-10', 'write_off', NULL, 2, 4, 44400.00),
(4, 'ПТ-0003', '2026-12-11', 'receipt',   4, 1, 2, 193200.00),
(5, 'РН-0002', '2026-12-12', 'write_off', NULL, 1, 4, 81500.00),
(6, 'ПТ-0004', '2026-12-14', 'receipt',   5, 1, 1, 129000.00);

INSERT INTO invoice_items (id, invoice_id, product_id, quantity, price) VALUES
(1,  1,  1, 500, 420.00),
(2,  1,  2, 100, 310.00),
(3,  2,  4, 8000, 19.50),
(4,  2,  5,  50, 108.00),
(5,  3,  1,  40, 420.00),
(6,  3,  3,  40, 690.00),
(7,  4,  9, 120, 1120.00),
(8,  4, 10,  60, 980.00),
(9,  5,  6,  50, 760.00),
(10, 5,  8,  30, 1450.00),
(11, 6, 11, 150, 620.00),
(12, 6, 12, 150, 240.00);

-- ============================================================
-- Примеры запросов: обеспечение достоверности и отчетность
-- ============================================================

-- 1. Остатки товаров с наименованием категории и склада
SELECT p.article,
       p.name AS product_name,
       c.name AS category,
       w.name AS warehouse,
       s.quantity,
       p.unit,
       p.price
  FROM stocks s
  JOIN products   p ON p.id = s.product_id
  JOIN categories c ON c.id = p.category_id
  JOIN warehouses w ON w.id = s.warehouse_id
 ORDER BY c.name, p.name;

-- 2. Обороты по накладной (сумма позиций должна совпадать с total_sum)
SELECT i.number,
       i.invoice_date,
       i.invoice_type,
       SUM(ii.quantity * ii.price) AS doc_sum
  FROM invoices i
  JOIN invoice_items ii ON ii.invoice_id = i.id
 GROUP BY i.id
HAVING doc_sum = i.total_sum;

-- 3. Товары с остатком ниже минимального
SELECT p.article,
       p.name,
       SUM(s.quantity) AS rest,
       p.min_quantity
  FROM products p
  JOIN stocks s ON s.product_id = p.id
 GROUP BY p.id
HAVING rest < p.min_quantity;

-- ============================================================
-- Хранимая процедура: прием товара на склад
-- ============================================================

DELIMITER $$

CREATE PROCEDURE sp_receive_goods (
  IN p_number      VARCHAR(20),
  IN p_date        DATE,
  IN p_supplier_id INT,
  IN p_warehouse_id INT,
  IN p_user_id     INT,
  IN p_product_id  INT,
  IN p_quantity    DECIMAL(12,2),
  IN p_price       DECIMAL(12,2)
)
BEGIN
  DECLARE v_invoice_id INT;

  START TRANSACTION;

  INSERT INTO invoices (number, invoice_date, invoice_type,
                        supplier_id, warehouse_id, user_id, total_sum)
  VALUES (p_number, p_date, 'receipt',
          p_supplier_id, p_warehouse_id, p_user_id, p_quantity * p_price);

  SET v_invoice_id = LAST_INSERT_ID();

  INSERT INTO invoice_items (invoice_id, product_id, quantity, price)
  VALUES (v_invoice_id, p_product_id, p_quantity, p_price);

  INSERT INTO stocks (product_id, warehouse_id, quantity)
  VALUES (p_product_id, p_warehouse_id, p_quantity)
  ON DUPLICATE KEY UPDATE quantity = quantity + p_quantity;

  COMMIT;
END$$

DELIMITER ;

-- Вызов процедуры из клиентской части:
-- CALL sp_receive_goods('ПТ-0005', '2026-12-15', 1, 1, 1, 3, 60, 690.00);

-- ============================================================
-- Триггер: контроль неположительного остатка
-- ============================================================

DELIMITER $$

CREATE TRIGGER trg_stocks_check
BEFORE UPDATE ON stocks
FOR EACH ROW
BEGIN
  IF NEW.quantity < 0 THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Остаток товара не может быть отрицательным';
  END IF;
END$$

DELIMITER ;

-- ============================================================
-- Распределение привилегий пользователей
-- ============================================================

CREATE USER 'bm_admin'   @'%' IDENTIFIED BY 'StrongAdminPass1!';
CREATE USER 'bm_manager' @'%' IDENTIFIED BY 'StrongManagerPass1!';
CREATE USER 'bm_store'   @'%' IDENTIFIED BY 'StrongStorePass1!';

GRANT ALL PRIVILEGES ON building_materials.* TO 'bm_admin'@'%';
GRANT SELECT, INSERT, UPDATE ON building_materials.* TO 'bm_manager'@'%';
GRANT SELECT, INSERT, UPDATE ON building_materials.stocks,
                               building_materials.invoices,
                               building_materials.invoice_items
        TO 'bm_store'@'%';

FLUSH PRIVILEGES;

-- Отзыв прав (пример):
-- REVOKE INSERT ON building_materials.* FROM 'bm_store'@'%';
