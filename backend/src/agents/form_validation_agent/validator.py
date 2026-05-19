from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import re
from enum import Enum

class FieldType(Enum):
    TEXT = "text"
    EMAIL = "email"
    NUMBER = "number"
    DATE = "date"
    TEL = "tel"
    URL = "url"
    PASSWORD = "password"
    CHECKBOX = "checkbox"
    RADIO = "radio"
    SELECT = "select"
    TEXTAREA = "textarea"

@dataclass
class ValidationRule:
    type: str
    value: Any
    message: Optional[str] = None
    
class FormValidator:
    """Advanced form validation analyzer"""
    
    @staticmethod
    def analyze_form_inputs(form_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze all inputs in a form for validation rules"""
        
        validation_rules = {}
        
        for input_field in form_data.get('inputs', []):
            field_name = input_field.get('name') or input_field.get('id')
            if not field_name:
                continue
                
            rules = []
            
            # Required field
            if input_field.get('required'):
                rules.append(ValidationRule('required', True, "This field is required"))
                
            # Length constraints
            if input_field.get('minLength'):
                rules.append(ValidationRule('min_length', input_field['minLength'], 
                    f"Minimum {input_field['minLength']} characters required"))
            if input_field.get('maxLength'):
                rules.append(ValidationRule('max_length', input_field['maxLength'],
                    f"Maximum {input_field['maxLength']} characters allowed"))
                
            # Numerical constraints
            if input_field.get('min') is not None:
                rules.append(ValidationRule('min_value', input_field['min'],
                    f"Value must be at least {input_field['min']}"))
            if input_field.get('max') is not None:
                rules.append(ValidationRule('max_value', input_field['max'],
                    f"Value must be at most {input_field['max']}"))
                
            # Pattern validation (regex)
            if input_field.get('pattern'):
                rules.append(ValidationRule('pattern', input_field['pattern'],
                    "Does not match required pattern"))
                
            # Field type specific rules
            field_type = input_field.get('type', 'text')
            
            if field_type == 'email':
                rules.append(ValidationRule('email', True, "Must be a valid email address"))
                rules.append(ValidationRule('pattern', r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
                    "Invalid email format"))
            elif field_type == 'url':
                rules.append(ValidationRule('url', True, "Must be a valid URL"))
            elif field_type == 'tel':
                rules.append(ValidationRule('pattern', r'^[\+]?[(]?[0-9]{1,3}[)]?[-\s\.]?[(]?[0-9]{1,4}[)]?[-\s\.]?[0-9]{1,4}[-\s\.]?[0-9]{1,9}$',
                    "Invalid phone number"))
            elif field_type == 'number':
                rules.append(ValidationRule('numeric', True, "Must be a number"))
                
            # Custom validation detection from data attributes
            for attr in ['data-validate', 'data-validation', 'data-rule']:
                if input_field.get(attr):
                    rules.append(ValidationRule('custom', input_field[attr], 
                        "Custom validation failed"))
                    
            # Autocomplete recommendations
            autocomplete = input_field.get('autocomplete')
            if autocomplete:
                rules.append(ValidationRule('autocomplete', autocomplete))
                
            validation_rules[field_name] = {
                'type': field_type,
                'rules': [{'type': r.type, 'value': r.value, 'message': r.message} for r in rules],
                'placeholder': input_field.get('placeholder'),
                'required': input_field.get('required', False),
                'disabled': input_field.get('disabled', False)
            }
            
        return validation_rules
        
    @staticmethod
    async def generate_validation_tests(validation_rules: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate test cases for validation rules"""
        
        test_cases = []
        
        for field_name, rules in validation_rules.items():
            # Positive test cases
            if rules['type'] == 'email':
                test_cases.append({
                    'field': field_name,
                    'type': 'positive',
                    'value': 'user@example.com',
                    'expected': 'valid'
                })
                test_cases.append({
                    'field': field_name,
                    'type': 'negative',
                    'value': 'invalid-email',
                    'expected': 'invalid',
                    'error_message': 'Invalid email format'
                })
                
            # Length validation
            for rule in rules['rules']:
                if rule['type'] == 'min_length':
                    test_cases.append({
                        'field': field_name,
                        'type': 'boundary',
                        'value': 'A' * rule['value'],
                        'expected': 'valid'
                    })
                    test_cases.append({
                        'field': field_name,
                        'type': 'boundary',
                        'value': 'A' * (rule['value'] - 1),
                        'expected': 'invalid'
                    })
                elif rule['type'] == 'max_length':
                    test_cases.append({
                        'field': field_name,
                        'type': 'boundary',
                        'value': 'A' * rule['value'],
                        'expected': 'valid'
                    })
                    test_cases.append({
                        'field': field_name,
                        'type': 'boundary',
                        'value': 'A' * (rule['value'] + 1),
                        'expected': 'invalid'
                    })
                    
            # Required field tests
            if rules['required']:
                test_cases.append({
                    'field': field_name,
                    'type': 'negative',
                    'value': '',
                    'expected': 'invalid',
                    'error_message': 'This field is required'
                })
                
        return test_cases
        
    @staticmethod
    async def detect_cross_field_validation(forms: List[Dict]) -> List[Dict]:
        """Detect validation that depends on multiple fields"""
        
        cross_field_rules = []
        
        for form in forms:
            inputs = {inp.get('name'): inp for inp in form['inputs'] if inp.get('name')}
            
            # Password confirmation detection
            if 'password' in inputs and 'confirm_password' in inputs:
                cross_field_rules.append({
                    'type': 'confirmation',
                    'primary_field': 'password',
                    'secondary_field': 'confirm_password',
                    'condition': 'values must match',
                    'error_message': 'Passwords do not match'
                })
                
            # Conditional required fields
            conditional_checks = [
                ('country', 'state', 'State required when country selected'),
                ('payment_method', 'card_number', 'Card number required for credit card payment')
            ]
            
            for trigger, dependent, message in conditional_checks:
                if trigger in inputs and dependent in inputs:
                    cross_field_rules.append({
                        'type': 'conditional_required',
                        'trigger_field': trigger,
                        'dependent_field': dependent,
                        'condition': f'{dependent} required if {trigger} has value',
                        'error_message': message
                    })
                    
        return cross_field_rules