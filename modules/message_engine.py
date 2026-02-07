"""
Message Engine Module
Handles template variable substitution
"""

import re


class MessageEngine:
    def __init__(self):
        self.variable_pattern = re.compile(r'\{\{(\w+)\}\}')
        
    def process(self, template, contact_data):
        """
        Process template with contact data
        
        Args:
            template: Message template with {{variable}} placeholders
            contact_data: Dictionary of contact data
            
        Returns:
            Processed message string
        """
        def replace_var(match):
            var_name = match.group(1).lower()
            
            # Try exact match first
            if var_name in contact_data:
                return str(contact_data[var_name])
                
            # Try case-insensitive match
            for key, value in contact_data.items():
                if key.lower() == var_name:
                    return str(value)
                    
            # Try with underscores replaced by spaces
            var_with_spaces = var_name.replace('_', ' ')
            for key, value in contact_data.items():
                if key.lower() == var_with_spaces:
                    return str(value)
                    
            # Return original if not found
            return match.group(0)
            
        return self.variable_pattern.sub(replace_var, template)
        
    def extract_variables(self, template):
        """
        Extract all variable names from template
        
        Args:
            template: Message template string
            
        Returns:
            List of variable names
        """
        matches = self.variable_pattern.findall(template)
        return list(set(matches))
        
    def validate(self, template, available_columns):
        """
        Validate template against available columns
        
        Args:
            template: Message template string
            available_columns: List of column names from Excel
            
        Returns:
            Tuple of (is_valid, missing_variables)
        """
        variables = self.extract_variables(template)
        normalized_columns = [c.lower().replace(' ', '_') for c in available_columns]
        
        missing = []
        for var in variables:
            var_lower = var.lower()
            if var_lower not in normalized_columns:
                # Check partial matches
                found = False
                for col in normalized_columns:
                    if var_lower in col or col in var_lower:
                        found = True
                        break
                if not found:
                    missing.append(var)
                    
        return len(missing) == 0, missing
