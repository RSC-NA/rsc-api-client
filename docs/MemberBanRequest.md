# MemberBanRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | [**BanKindEnum**](BanKindEnum.md) |  | 
**note** | **str** | Why the member is banned. Staff only; never shown to the member. | 
**expires_at** | **datetime** | When the ban ends. Null for a permanent ban. | 
**executor** | **int** | Discord ID of the admin issuing the ban. | 

## Example

```python
from rscapi.models.member_ban_request import MemberBanRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MemberBanRequest from a JSON string
member_ban_request_instance = MemberBanRequest.from_json(json)
# print the JSON string representation of the object
print(MemberBanRequest.to_json())

# convert the object into a dict
member_ban_request_dict = member_ban_request_instance.to_dict()
# create an instance of MemberBanRequest from a dict
member_ban_request_from_dict = MemberBanRequest.from_dict(member_ban_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


