# Simple LLM API Interface
This repo contains a simple set of reusable scripts for iteracting with the OpenAI API and the Ollama API in python.

## Quick Start
When re-using the module, make sure to create a file called api_key.txt in the root directory. This allows the module to connect to web APIs

The structure of api_key.txt is as follows:
```
[
{
	"OpenAI":{
		"API_KEY": "<Your API Key>",
		"Models":{
			"gpt-4o":[
				"temperature",
				"seed"
			]
		},
    "Gemma":{
            "Models":{
                "gemma3:1b":[
                    "temperature",
                    "seed"
                ]
            }
        }
	}
}
]
```

*Note, the parameters dictionary is deprecated and not currently required

This JSON structure can be extended to cover different models and different model families.

For model families with different API structures to the one employed by Ollama, a specific promting function needs to be made for that family of models.

## Basic use
Instantiate LLM object
`model = LLM(<model_family>: str, <model>: str)`

Prompt model
```
response: str
response = model.prompt(<message_list>: List, <response_struct>: pydantic.BaseModel, **params)
```

Happy prompting
