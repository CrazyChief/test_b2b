from drf_yasg.generators import OpenAPISchemaGenerator
# from drf_yasg.inspectors import SwaggerAutoSchema
from drf_yasg_json_api.inspectors import SwaggerAutoSchema


class CustomSchemaGenerator(OpenAPISchemaGenerator):
    """
    Extends default schema generator
    """

    def get_schema(self, request=None, public=False):
        """
        Add https schema in schema list
        """
        schema = super().get_schema(request, public)
        schema.schemes = ["http", "https"]
        return schema


class CustomSwaggerAutoSchema(SwaggerAutoSchema):
    def get_tags(self, operation_keys=None):
        operation_keys = operation_keys or self.operation_keys

        tags = self.overrides.get("tags")
        if not tags:
            if operation_keys[0] == "api":
                tags = [operation_keys[2]]
            else:
                tags = [operation_keys[0]]

        if hasattr(self.view, "swagger_tags"):
            tags = self.view.swagger_tags

        return tags
