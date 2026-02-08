-- seed Countries
DECLARE @SeedCountry TABLE (
    Id INT PRIMARY KEY,
    Name NVARCHAR(100)
);

INSERT INTO @SeedCountry (Id, Name) VALUES
    (1, 'India'),
    (2, 'USA'),
    (3, 'UK'),
    (4, 'Australia'),
    (5, 'Canada'),
    (6, 'Germany'),
    (7, 'France'),
    (8, 'Japan'),
    (9, 'Brazil'),
    (10, 'South Africa');

MERGE INTO Countries AS target
USING @SeedCountry AS source
    ON target.Id = source.Id
WHEN MATCHED THEN
    UPDATE SET Name = source.Name
WHEN NOT MATCHED THEN
    INSERT (Id, Name) VALUES (source.Id, source.Name);

-- Seed States
DECLARE @SeedState TABLE (
    Id INT PRIMARY KEY,
    Name NVARCHAR(100),
    CountryId INT
);

INSERT INTO @SeedState (Id, Name, CountryId) VALUES
    (1, 'West Bengal', 1),
    (2, 'California', 2),
    (3, 'Texas', 2),
    (4, 'Queensland', 4),
    (5, 'Ontario', 5),
    (6, 'Bavaria', 6),
    (7, 'Île-de-France', 7),
    (8, 'Tokyo', 8),
    (9, 'São Paulo', 9),
    (10, 'Gauteng', 10);

MERGE INTO States AS target
USING @SeedState AS source
    ON target.Id = source.Id
WHEN MATCHED THEN
    UPDATE SET Name = source.Name, CountryId = source.CountryId
WHEN NOT MATCHED THEN
    INSERT (Id, Name, CountryId) VALUES (source.Id, source.Name, source.CountryId);

-- Seed Cities
DECLARE @SeedCity TABLE (
    Id INT PRIMARY KEY,
    Name NVARCHAR(100),
    StateId INT
);

INSERT INTO @SeedCity (Id, Name, StateId) VALUES
    (1, 'Kolkata', 1),
    (2, 'Los Angeles', 2),
    (3, 'Houston', 3),
    (4, 'Brisbane', 4),
    (5, 'Toronto', 5),
    (6, 'Munich', 6),
    (7, 'Paris', 7),
    (8, 'Tokyo City', 8),
    (9, 'São Paulo City', 9),
    (10, 'Johannesburg', 10);

MERGE INTO Cities AS target
USING @SeedCity AS source
    ON target.Id = source.Id
WHEN MATCHED THEN
    UPDATE SET Name = source.Name, StateId = source.StateId
WHEN NOT MATCHED THEN
    INSERT (Id, Name, StateId) VALUES (source.Id, source.Name, source.StateId);

-- Seed Towns
DECLARE @SeedTown TABLE (
    Id INT PRIMARY KEY,
    Name NVARCHAR(100),
    CityId INT
);

INSERT INTO @SeedTown (Id, Name, CityId) VALUES
    (1, 'Salt Lake', 1),
    (2, 'Hollywood', 2),
    (3, 'Downtown', 3),
    (4, 'South Bank', 4),
    (5, 'Scarborough', 5),
    (6, 'Schwabing', 6),
    (7, 'Montreal', 7),
    (8, 'Shibuya', 8),
    (9, 'Pinheiros', 9),
    (10, 'Sandton', 10);

MERGE INTO Towns AS target
USING @SeedTown AS source
    ON target.Id = source.Id
WHEN MATCHED THEN
    UPDATE SET Name = source.Name, CityId = source.CityId
WHEN NOT MATCHED THEN
    INSERT (Id, Name, CityId) VALUES (source.Id, source.Name, source.CityId);

-- Seed Currencies
DECLARE @SeedCurrency TABLE (
    Id INT PRIMARY KEY,
    Name NVARCHAR(50)
);

INSERT INTO @SeedCurrency (Id, Name) VALUES
    (1, 'INR'),
    (2, 'USD'),
    (3, 'GBP'),
    (4, 'AUD'),
    (5, 'CAD'),
    (6, 'EUR'),
    (7, 'JPY'),
    (8, 'BRL'),
    (9, 'ZAR'),
    (10, 'CNY');

MERGE INTO Currencies AS target
USING @SeedCurrency AS source
    ON target.Id = source.Id
WHEN MATCHED THEN
    UPDATE SET Name = source.Name
WHEN NOT MATCHED THEN
    INSERT (Id, Name) VALUES (source.Id, source.Name);

-- Seed DealTypes
DECLARE @SeedDealType TABLE (
    Id INT PRIMARY KEY,
    Type NVARCHAR(50)
);

INSERT INTO @SeedDealType (Id, Type) VALUES
    (1, 'Sale'),
    (2, 'Rent');

MERGE INTO DealTypes AS target
USING @SeedDealType AS source
    ON target.Id = source.Id
WHEN MATCHED THEN
    UPDATE SET Type = source.Type
WHEN NOT MATCHED THEN
    INSERT (Id, Type) VALUES (source.Id, source.Type);

-- Seed Orientations
DECLARE @SeedOrientation TABLE (
    Id INT PRIMARY KEY,
    Name NVARCHAR(50)
);

INSERT INTO @SeedOrientation (Id, Name) VALUES
    (1, 'North'),
    (2, 'South'),
    (3, 'East'),
    (4, 'West'),
    (5, 'North-East'),
    (6, 'North-West'),
    (7, 'South-East'),
    (8, 'South-West');

MERGE INTO Orientations AS target
USING @SeedOrientation AS source
    ON target.Id = source.Id
WHEN MATCHED THEN
    UPDATE SET Name = source.Name
WHEN NOT MATCHED THEN
    INSERT (Id, Name) VALUES (source.Id, source.Name);

-- Seed PropertyTypes
DECLARE @SeedPropertyType TABLE (
    Id INT PRIMARY KEY,
    Type NVARCHAR(50)
);

INSERT INTO @SeedPropertyType (Id, Type) VALUES
    (1, 'Apartment'),
    (2, 'Villa'),
    (3, 'Bungalow'),
    (4, 'Penthouse'),
    (5, 'Studio'),
    (6, 'Duplex'),
    (10, 'Farmhouse');

MERGE INTO PropertyTypes AS target
USING @SeedPropertyType AS source
    ON target.Id = source.Id
WHEN MATCHED THEN
    UPDATE SET Type = source.Type
WHEN NOT MATCHED THEN
    INSERT (Id, Type) VALUES (source.Id, source.Type);

-- Seed Features
DECLARE @SeedFeature TABLE (
    Id INT PRIMARY KEY,
    Name NVARCHAR(100)
);

INSERT INTO @SeedFeature (Id, Name) VALUES
    (1, 'Swimming Pool'),
    (2, 'Gym'),
    (3, 'Garden'),
    (4, 'Parking'),
    (5, 'Lift'),
    (6, 'Security'),
    (7, 'Club House'),
    (8, 'Play Area'),
    (9, 'Power Backup');

MERGE INTO Features AS target
USING @SeedFeature AS source
    ON target.Id = source.Id
WHEN MATCHED THEN
    UPDATE SET Name = source.Name
WHEN NOT MATCHED THEN
    INSERT (Id, Name) VALUES (source.Id, source.Name);
