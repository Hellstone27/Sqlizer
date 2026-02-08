from Business.Models.dealerResponseDto import DealerResponseDto
from Business.Models.propertyResponseDto import PropertyResponseDto
from Repo.Schemas import Property, Dealer


def mapDealer(dealerSchema: Dealer):
    return DealerResponseDto(
        Id=dealerSchema.Id,
        Name=dealerSchema.Name,
        Address=dealerSchema.Address,
        ContactNo=dealerSchema.ContactNo,
        Email=dealerSchema.Email,
        Rating=dealerSchema.Rating
    )


def mapProperty(propertySchema: Property):
    return PropertyResponseDto(
        Id=propertySchema.Id,
        Name=propertySchema.Name,
        Price=float(propertySchema.Price),
        PropertyPics=[p.Url for p in propertySchema.PropertyPics],
        Views=propertySchema.Views,
        Rooms=propertySchema.Rooms,
        Bathrooms=propertySchema.Bathrooms,
        Description=propertySchema.Description,
        # Age=propertySchema.Age,  -- todo
        Currency=propertySchema.Currency.Name,
        Address=propertySchema.Address,
        ZipCode=propertySchema.ZipCode,
        Latitude=propertySchema.Latitude,
        Longitude=propertySchema.Longitude,
        Country=propertySchema.Country.Name,
        State=propertySchema.State.Name,
        City=propertySchema.City.Name,
        Town=propertySchema.Town.Name,
        Orientation=propertySchema.Orientation.Name,
        DealType=propertySchema.DealType.Type,
        PropertyType=propertySchema.PropertyType.Type,
        Dealer=mapDealer(propertySchema.Dealer),
        Features=[f.Name for f in propertySchema.Features],
        Discount=propertySchema.Discount
    )


def mapProperties(propertySchemas: list[Property]):
    return [mapProperty(schema) for schema in propertySchemas]
