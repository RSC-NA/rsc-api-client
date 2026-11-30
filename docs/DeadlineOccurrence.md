# DeadlineOccurrence


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**at** | **datetime** |  | 
**tier** | **str** |  | 

## Example

```python
from rscapi.models.deadline_occurrence import DeadlineOccurrence

# TODO update the JSON string below
json = "{}"
# create an instance of DeadlineOccurrence from a JSON string
deadline_occurrence_instance = DeadlineOccurrence.from_json(json)
# print the JSON string representation of the object
print(DeadlineOccurrence.to_json())

# convert the object into a dict
deadline_occurrence_dict = deadline_occurrence_instance.to_dict()
# create an instance of DeadlineOccurrence from a dict
deadline_occurrence_from_dict = DeadlineOccurrence.from_dict(deadline_occurrence_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


