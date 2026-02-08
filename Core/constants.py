SQL_SELECT_COUNTRIES = "select distinct * from countries"
SQL_SELECT_STATES = "select distinct * from states"
SQL_SELECT_CITIES = "select distinct * from cities"
SQL_SELECT_TOWNS = "select distinct * from towns"
SQL_SELECT_CURRENCIES = "select distinct * from currencies"
SQL_SELECT_DEAL_TYPES = "select distinct * from dealTypes"
SQL_SELECT_PROPERTY_TYPES = "select distinct * from propertyTypes"
SQL_SELECT_ORIENTATIONS = "select distinct * from orientations"
SQL_SELECT_FEATURES = "select distinct * from features"
SQL_PROPERTY_DETAILS_VIEW = """
VW_PropertyDetails(
    Id int NULL
    Name varchar -1
    Description varchar -1
    Price float NULL
    Currency varchar 100
    Address varchar -1
    ZipCode varchar -1
    Latitude numeric NULL
    Longitude numeric NULL
    Country varchar 500
    State varchar 255
    City varchar 500
    Town varchar 255
    Orientation varchar 255
    DealType varchar 255
    PropertyType varchar 255
    Dealer varchar 500
    Dealer Address varchar -1
    Dealer Contact varchar 15
    Dealer Email varchar 200
    Dealer Rating int NULL
    Discount int NULL
    Views int NULL
)
"""