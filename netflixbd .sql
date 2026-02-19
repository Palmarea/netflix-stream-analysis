CREATE DATABASE NetlixStreaming; 
USE NetlixStreaming;
CREATE TABLE content (
    content_id     VARCHAR(10)    PRIMARY KEY,
    type           VARCHAR(10)    NOT NULL,
    title          VARCHAR(300)   NOT NULL,
    director       VARCHAR(500)   NOT NULL DEFAULT 'Unknown',
    cast_members   TEXT           NOT NULL,
    description    TEXT           NULL,
    date_added     DATE           NULL,
    year_added     INT            NULL,
    month_added    INT            NULL,
    release_year   INT            NOT NULL,
    rating         VARCHAR(10)    NOT NULL DEFAULT 'Unrated',
    duration_value INT            NULL,
    duration_unit  VARCHAR(10)    NULL
);

CREATE TABLE genre (
    genre_id   INT AUTO_INCREMENT PRIMARY KEY,
    genre_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE content_genre (
    content_id VARCHAR(10) NOT NULL,
    genre_id   INT         NOT NULL,
    PRIMARY KEY (content_id, genre_id),
    FOREIGN KEY (content_id) REFERENCES content(content_id),
    FOREIGN KEY (genre_id)   REFERENCES genre(genre_id)
);

CREATE TABLE country (
    country_id   INT AUTO_INCREMENT PRIMARY KEY,
    country_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE content_country (
    content_id VARCHAR(10) NOT NULL,
    country_id INT         NOT NULL,
    PRIMARY KEY (content_id, country_id),
    FOREIGN KEY (content_id) REFERENCES content(content_id),
    FOREIGN KEY (country_id) REFERENCES country(country_id)
);

CREATE INDEX IX_content_type   ON content(type);
CREATE INDEX IX_content_year   ON content(release_year);
CREATE INDEX IX_content_rating ON content(rating);
CREATE INDEX IX_content_date   ON content(date_added);