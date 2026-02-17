"""Products service module."""
from ..repositories.products import products_repository
from ..repositories.vendors import vendors_repository
from ..schemas.product import ProductCreateSchema, ProductReadSchema


class ProductsService:
    """Logic layer for managing Product objects"""
    async def create(self, create_obj: ProductCreateSchema) -> ProductReadSchema:
        create_obj_dict = create_obj.model_dump()
        if vendor_data := create_obj_dict.pop("vendor", None):
            vendor  = await vendors_repository.create(**vendor_data)
            create_obj_dict['vendor_id'] = vendor.id
        product = await products_repository.create(**create_obj_dict)
        return ProductReadSchema.model_validate(product)
    
products_service = ProductsService()