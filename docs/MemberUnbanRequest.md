# MemberUnbanRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | [**BanKindEnum**](BanKindEnum.md) |  | 
**note** | **str** |  | [optional] [default to '']
**executor** | **int** | Discord ID of the admin lifting the ban. | 

## Example

```python
from rscapi.models.member_unban_request import MemberUnbanRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MemberUnbanRequest from a JSON string
member_unban_request_instance = MemberUnbanRequest.from_json(json)
# print the JSON string representation of the object
print(MemberUnbanRequest.to_json())

# convert the object into a dict
member_unban_request_dict = member_unban_request_instance.to_dict()
# create an instance of MemberUnbanRequest from a dict
member_unban_request_from_dict = MemberUnbanRequest.from_dict(member_unban_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


