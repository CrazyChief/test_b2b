from drf_yasg import openapi

date_time_manual_parameters = [
    openapi.Parameter(
        name="filter[created]",
        in_=openapi.IN_QUERY,
        description="Filter by creation date",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z",
    ),
    openapi.Parameter(
        name="filter[modified]",
        in_=openapi.IN_QUERY,
        description="Filter by last modification date",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z",
    ),
    openapi.Parameter(
        name="filter[created__lt]",
        in_=openapi.IN_QUERY,
        description="Creation date less than",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z",
    ),
    openapi.Parameter(
        name="filter[created__gt]",
        in_=openapi.IN_QUERY,
        description="Creation date greater than",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z",
    ),
    openapi.Parameter(
        name="filter[created__gte]",
        in_=openapi.IN_QUERY,
        description="Creation date greater than or equal",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z",
    ),
    openapi.Parameter(
        name="filter[created__lte]",
        in_=openapi.IN_QUERY,
        description="Creation date less than or equal",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z",
    ),
    openapi.Parameter(
        name="filter[modified__lt]",
        in_=openapi.IN_QUERY,
        description="Last modification date less than",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z",
    ),
    openapi.Parameter(
        name="filter[modified__gt]",
        in_=openapi.IN_QUERY,
        description="Last modification date greater than",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z",
    ),
    openapi.Parameter(
        name="filter[modified__gte]",
        in_=openapi.IN_QUERY,
        description="Last modification date greater than or equal",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z",
    ),
    openapi.Parameter(
        name="filter[modified__lte]",
        in_=openapi.IN_QUERY,
        description="Last modification date less than or equal",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z",
    ),
    openapi.Parameter(
        name="filter[modified__in]",
        in_=openapi.IN_QUERY,
        description="Last modification date in a list",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z,2023-10-02T00:00:00Z",
    ),
    openapi.Parameter(
        name="filter[created__in]",
        in_=openapi.IN_QUERY,
        description="Creation date in a list",
        type=openapi.TYPE_STRING,
        required=False,
        example="2023-10-01T00:00:00Z,2023-10-02T00:00:00Z",
    ),
]

wallet_manual_parameters = [
    # Pagination parameters
    openapi.Parameter(
        name="page[number]",
        in_=openapi.IN_QUERY,
        description="Page number in the pagination set",
        type=openapi.TYPE_INTEGER,
        required=False,
        example=1,
    ),
    openapi.Parameter(
        name="page[size]",
        in_=openapi.IN_QUERY,
        description="Number of results per page",
        type=openapi.TYPE_INTEGER,
        required=False,
        example=10,
    ),
    # Filtering parameters (using JSON:API filter syntax)
    openapi.Parameter(
        name="filter[balance]",
        in_=openapi.IN_QUERY,
        description="Exact balance filter",
        type=openapi.TYPE_NUMBER,
        required=False,
    ),
    openapi.Parameter(
        name="filter[balance__lt]",
        in_=openapi.IN_QUERY,
        description="Balance less than",
        type=openapi.TYPE_NUMBER,
        required=False,
    ),
    openapi.Parameter(
        name="filter[balance__gt]",
        in_=openapi.IN_QUERY,
        description="Balance greater than",
        type=openapi.TYPE_NUMBER,
        required=False,
    ),
    openapi.Parameter(
        name="filter[balance__gte]",
        in_=openapi.IN_QUERY,
        description="Balance greater than or equal",
        type=openapi.TYPE_NUMBER,
        required=False,
    ),
    openapi.Parameter(
        name="filter[balance__lte]",
        in_=openapi.IN_QUERY,
        description="Balance less than or equal",
        type=openapi.TYPE_NUMBER,
        required=False,
    ),
    openapi.Parameter(
        name="filter[balance__in]",
        in_=openapi.IN_QUERY,
        description="Comma-separated list of balances",
        type=openapi.TYPE_STRING,
        required=False,
    ),
    openapi.Parameter(
        name="filter[label__icontains]",
        in_=openapi.IN_QUERY,
        description="Label contains (case-insensitive)",
        type=openapi.TYPE_STRING,
        required=False,
    ),
    openapi.Parameter(
        name="filter[label__iexact]",
        in_=openapi.IN_QUERY,
        description="Exact label match (case-insensitive)",
        type=openapi.TYPE_STRING,
        required=False,
    ),
    openapi.Parameter(
        name="filter[label__contains]",
        in_=openapi.IN_QUERY,
        description="Label contains (case-sensitive)",
        type=openapi.TYPE_STRING,
        required=False,
    ),
    # Search parameter
    openapi.Parameter(
        name="filter[search]",
        in_=openapi.IN_QUERY,
        description="Search across label and balance fields",
        type=openapi.TYPE_STRING,
        required=False,
    ),
    # Sorting parameter
    openapi.Parameter(
        name="sort",
        in_=openapi.IN_QUERY,
        description="Comma-separated list of fields to sort by. Prefix with '-' for descending order",
        type=openapi.TYPE_STRING,
        required=False,
        example="label,-balance",
    ),
] + date_time_manual_parameters

transaction_manual_parameters = [
    # Pagination parameters
    openapi.Parameter(
        name="page[number]",
        in_=openapi.IN_QUERY,
        description="Page number in the pagination set",
        type=openapi.TYPE_INTEGER,
        required=False,
        example=1,
    ),
    openapi.Parameter(
        name="page[size]",
        in_=openapi.IN_QUERY,
        description="Number of results per page",
        type=openapi.TYPE_INTEGER,
        required=False,
        example=10,
    ),
    # Filtering parameters (using JSON:API filter syntax)
    openapi.Parameter(
        name="filter[amount]",
        in_=openapi.IN_QUERY,
        description="Exact amount filter",
        type=openapi.TYPE_NUMBER,
        required=False,
    ),
    openapi.Parameter(
        name="filter[amount__lt]",
        in_=openapi.IN_QUERY,
        description="Amount less than",
        type=openapi.TYPE_NUMBER,
        required=False,
    ),
    openapi.Parameter(
        name="filter[amount__gt]",
        in_=openapi.IN_QUERY,
        description="Amount greater than",
        type=openapi.TYPE_NUMBER,
        required=False,
    ),
    openapi.Parameter(
        name="filter[amount__gte]",
        in_=openapi.IN_QUERY,
        description="Amount greater than or equal",
        type=openapi.TYPE_NUMBER,
        required=False,
    ),
    openapi.Parameter(
        name="filter[amount__lte]",
        in_=openapi.IN_QUERY,
        description="Amount less than or equal",
        type=openapi.TYPE_NUMBER,
        required=False,
    ),
    openapi.Parameter(
        name="filter[amount__in]",
        in_=openapi.IN_QUERY,
        description="Comma-separated list of amounts",
        type=openapi.TYPE_STRING,
        required=False,
    ),
    openapi.Parameter(
        name="filter[txid]",
        in_=openapi.IN_QUERY,
        description="Exact transaction ID",
        type=openapi.TYPE_STRING,
        required=False,
    ),
] + date_time_manual_parameters

error_json_api_schema = {
    400: openapi.Response(
        description="JSON:API Error",
        schema=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "errors": openapi.Schema(
                    type=openapi.TYPE_ARRAY,
                    items=openapi.Items(
                        type=openapi.TYPE_OBJECT,
                        properties={
                            "status": openapi.Schema(type=openapi.TYPE_STRING),
                            "detail": openapi.Schema(type=openapi.TYPE_STRING),
                            "source": openapi.Schema(
                                type=openapi.TYPE_OBJECT,
                                properties={
                                    "pointer": openapi.Schema(
                                        type=openapi.TYPE_STRING, example="/data/attributes/name"
                                    ),
                                },
                            ),
                        },
                    ),
                )
            },
        ),
    )
}
