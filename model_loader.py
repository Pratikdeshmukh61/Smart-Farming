# ... existing code ...
# Updated PLANT_CLASSES with disease information
PLANT_DISEASES = {
    'Apple___Apple_scab': {
        'name': 'Apple Scab',
        'symptoms': 'Dark brown or olive green spots on leaves and fruits',
        'solutions': [
            'Remove and destroy infected leaves',
            'Apply fungicides in early spring',
            'Maintain good air circulation by proper pruning',
            'Plant disease-resistant apple varieties'
        ]
    },
    'Apple___Black_rot': {
        'name': 'Black Rot',
        'symptoms': 'Purple spots on leaves, rotting fruit with dark rings',
        'solutions': [
            'Remove infected fruit and cankers',
            'Prune out dead or diseased branches',
            'Apply fungicides during growing season',
            'Maintain proper tree spacing'
        ]
    },
    'Apple___Cedar_apple_rust': {
        'name': 'Cedar Apple Rust',
        'symptoms': 'Bright orange-yellow spots on leaves and fruits',
        'solutions': [
            'Remove nearby cedar trees (alternate host)',
            'Apply preventive fungicides',
            'Plant resistant varieties',
            'Maintain good air circulation'
        ]
    },
    'Apple___healthy': {
        'name': 'Healthy Apple Plant',
        'symptoms': 'No disease symptoms',
        'solutions': [
            'Continue regular maintenance',
            'Monitor for early signs of disease',
            'Maintain proper watering schedule',
            'Regular pruning and fertilization'
        ]
    },
    'Blueberry___healthy': {
        'name': 'Healthy Blueberry Plant',
        'symptoms': 'No disease symptoms',
        'solutions': [
            'Maintain soil pH between 4.5-5.5',
            'Regular watering and mulching',
            'Proper pruning annually',
            'Monitor for pest infestations'
        ]
    },
    'Cherry___Powdery_mildew': {
        'name': 'Cherry Powdery Mildew',
        'symptoms': 'White powdery coating on leaves and stems',
        'solutions': [
            'Improve air circulation',
            'Apply fungicides at first sign of disease',
            'Remove infected leaves and branches',
            'Avoid overhead watering'
        ]
    },
    'Cherry___healthy': {
        'name': 'Healthy Cherry Plant',
        'symptoms': 'No disease symptoms',
        'solutions': [
            'Regular pruning and maintenance',
            'Proper fertilization schedule',
            'Monitor for disease symptoms',
            'Maintain good air circulation'
        ]
    }
}

# Update the existing PLANT_CLASSES list to match the keys
PLANT_CLASSES = list(PLANT_DISEASES.keys())
# Add this after the PLANT_CLASSES definition
PLANT_DISEASES_INFO = {
    'Apple___Apple_scab': {
        'name': 'Apple Scab',
        'symptoms': 'Dark brown or olive green spots on leaves and fruits',
        'solutions': [
            'Remove and destroy infected leaves',
            'Apply fungicides in early spring',
            'Maintain good air circulation by proper pruning',
            'Plant disease-resistant apple varieties'
        ]
    },
    'Apple___Black_rot': {
        'name': 'Black Rot',
        'symptoms': 'Purple spots on leaves, rotting fruit with dark rings',
        'solutions': [
            'Remove infected fruit and cankers',
            'Prune out dead or diseased branches',
            'Apply fungicides during growing season',
            'Maintain proper tree spacing'
        ]
    },
    'Apple___Cedar_apple_rust': {
        'name': 'Cedar Apple Rust',
        'symptoms': 'Bright orange-yellow spots on leaves and fruits',
        'solutions': [
            'Remove nearby cedar trees (alternate host)',
            'Apply preventive fungicides',
            'Plant resistant varieties',
            'Maintain good air circulation'
        ]
    },
    'Apple___healthy': {
        'name': 'Healthy Apple Plant',
        'solutions': ['Continue regular maintenance', 'Monitor for early signs of disease']
    },
    'Blueberry___healthy': {
        'name': 'Healthy Blueberry Plant',
        'solutions': ['Maintain soil pH between 4.5-5.5', 'Regular watering and mulching']
    },
    'Cherry___Powdery_mildew': {
        'name': 'Cherry Powdery Mildew',
        'symptoms': 'White powdery coating on leaves and stems',
        'solutions': [
            'Improve air circulation',
            'Apply fungicides at first sign of disease',
            'Remove infected leaves and branches',
            'Avoid overhead watering'
        ]
    },
    'Cherry___healthy': {
        'name': 'Healthy Cherry Plant',
        'solutions': ['Regular pruning and maintenance', 'Monitor for disease symptoms']
    }
}