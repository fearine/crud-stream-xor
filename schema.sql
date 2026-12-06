-- Dump struktur database: CRUD Stream XOR
CREATE DATABASE IF NOT EXISTS crud_stream_xor
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE crud_stream_xor;

CREATE TABLE IF NOT EXISTS contacts (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    name_nonce VARBINARY(16) NOT NULL,
    name_cipher BLOB NOT NULL,
    name_tag VARBINARY(32) NOT NULL,
    email_nonce VARBINARY(16) NOT NULL,
    email_cipher BLOB NOT NULL,
    email_tag VARBINARY(32) NOT NULL,
    phone_nonce VARBINARY(16) NOT NULL,
    phone_cipher BLOB NOT NULL,
    phone_tag VARBINARY(32) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id)
) ENGINE=InnoDB;
