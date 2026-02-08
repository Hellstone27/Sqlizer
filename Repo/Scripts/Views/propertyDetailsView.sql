-- property details view
CREATE VIEW dbo.VW_PropertyDetails AS
SELECT
    P.Id,
    P.Name,
    P.Description,
    P.Rooms,
    P.Bathrooms,
    P.Price,
    P.Age,
    CUR.Name AS Currency,
    P.Address,
    P.ZipCode,
    P.Latitude,
    P.Longitude,
    GEOGRAPHY::POINT(P.Latitude, P.Longitude, 4326) AS Location,
    C.Name AS Country,
    S.Name AS State,
    CT.Name AS City,
    T.Name AS Town,
    O.Name AS Orientation,
    DT.Type AS DealType,
    PT.Type AS PropertyType,
    D.Name AS Dealer,
    D.Address AS [Dealer Address],
    D.ContactNo AS [Dealer Contact],
    D.Email AS [Dealer Email],
    D.Rating AS [Dealer Rating],
    P.Discount,
    P.Views,
    PP.PropertyPics,
    F.Features
FROM Properties P
    LEFT JOIN Currencies CUR ON P.CurrencyId = CUR.Id
    LEFT JOIN Countries C ON P.CountryId = C.Id
    LEFT JOIN States S ON P.StateId = S.Id
    LEFT JOIN Cities CT ON P.CityId = CT.Id
    LEFT JOIN Towns T ON P.TownId = T.Id
    LEFT JOIN Orientations O ON P.OrientationId = O.Id
    LEFT JOIN DealTypes DT ON P.DealTypeId = DT.Id
    LEFT JOIN PropertyTypes PT ON P.PropertyTypeId = PT.Id
    LEFT JOIN Dealers D ON P.DealerId = D.Id
    OUTER APPLY (
        SELECT STRING_AGG(PP.Url, ',') AS PropertyPics
        FROM PropertyPics PP
        WHERE PP.PropertyId = P.Id
    ) PP
    OUTER APPLY (
        SELECT STRING_AGG(F.Name, ',') AS Features
        FROM FeatureMappings FM
            INNER JOIN Features F ON FM.FeatureId = F.Id
        WHERE FM.PropertyId = P.Id
    ) F;
