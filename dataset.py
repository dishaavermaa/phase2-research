# dataset.py

WORLD_STATE_EXAMPLES = [
    {
        "id": 1,
        "prompt": "The ball is in the box. Where is the ball?",
        "answer": "box",
        "type": "simple_location"
    },
    {
        "id": 2,
        "prompt": "The apple is in the bag. Where is the apple?",
        "answer": "bag",
        "type": "simple_location"
    },
    {
        "id": 3,
        "prompt": "The key is on the table. Where is the key?",
        "answer": "table",
        "type": "simple_location"
    },
    {
        "id": 4,
        "prompt": "The ball is in the box. The ball is in the drawer. Where is the ball?",
        "answer": "drawer",
        "type": "overwrite_location"
    },
    {
        "id": 5,
        "prompt": "The apple is in the basket. The apple is in the fridge. Where is the apple?",
        "answer": "fridge",
        "type": "overwrite_location"
    },
    {
        "id": 6,
        "prompt": "The toy is in the box. The box is in the room. Where is the toy?",
        "answer": "room",
        "type": "nested_location"
    },
]