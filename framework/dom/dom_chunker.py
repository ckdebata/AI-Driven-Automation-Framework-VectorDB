from bs4 import BeautifulSoup
from typing import List, Dict, Any

class DOMChunker:
    """DOM parser for extracting UI elements from HTML."""
    
    def __init__(self, html: str):
        """
        Initialize DOM chunker with HTML content.
        
        Args:
            html: Raw HTML content
        """
        self.soup = BeautifulSoup(html, "html.parser")

    def get_inputs(self) -> List[Dict[str, Any]]:
        """
        Extract all input fields from the page.
        
        Returns:
            List of input field dictionaries
        """
        inputs = []
        for tag in self.soup.find_all("input"):
            # Include text, password, and inputs without explicit type (defaults to text)
            input_type = tag.get("type", "text")
            if input_type in ["text", "password"] and tag.get("name") not in ["_token", "csrf_token"]:
                inputs.append({
                    "tag": tag.name,
                    "type": input_type,
                    "id": tag.get("id"),
                    "name": tag.get("name"),
                    "class": tag.get("class"),
                    "placeholder": tag.get("placeholder"),
                    "selector": self._generate_selector(tag)
                })
        return inputs

    def get_buttons(self) -> List[Dict[str, Any]]:
        """
        Extract all clickable buttons and links.
        
        Returns:
            List of button/link dictionaries
        """
        buttons = []
        for tag in self.soup.find_all(["button", "a"]):
            text = tag.get_text(strip=True)
            if text:  # Only include buttons with text
                buttons.append({
                    "tag": tag.name,
                    "id": tag.get("id"),
                    "name": tag.get("name"),
                    "class": tag.get("class"),
                    "text": text,
                    "href": tag.get("href") if tag.name == "a" else None,
                    "selector": self._generate_selector(tag)
                })
        return buttons

    def get_menu_items(self) -> List[Dict[str, Any]]:
        """
        Extract menu items from navigation menus.
        
        Returns:
            List of menu item dictionaries
        """
        menu_items = []
        
        # Look for common menu containers
        nav_selectors = [
            "nav", "sidebar", "[role='navigation']", 
            ".menu", ".nav", "[class*='menu']"
        ]
        
        for nav_selector in nav_selectors:
            nav = self.soup.select_one(nav_selector)
            if nav:
                # Extract all clickable elements within nav
                for item in nav.find_all(["a", "li", "div", "span"]):
                    text = item.get_text(strip=True)
                    if text and len(text) > 2:  # Filter out tiny text
                        # Check if it's clickable or has a click handler
                        if item.name == "a" or item.get("onclick") or "cursor" in item.get("style", ""):
                            menu_items.append({
                                "tag": item.name,
                                "text": text,
                                "class": item.get("class"),
                                "id": item.get("id"),
                                "selector": self._generate_selector(item),
                                "data_attributes": {k: v for k, v in item.attrs.items() if k.startswith("data-")}
                            })
        
        # Also check for list items with links
        for li in self.soup.find_all("li"):
            link = li.find("a")
            if link:
                text = link.get_text(strip=True)
                if text:
                    menu_items.append({
                        "tag": "li",
                        "text": text,
                        "class": li.get("class"),
                        "id": li.get("id"),
                        "selector": self._generate_selector(link),
                        "data_attributes": {k: v for k, v in li.attrs.items() if k.startswith("data-")}
                    })
        
        return menu_items

    def get_all_clickables(self) -> List[Dict[str, Any]]:
        """
        Get all potentially clickable elements on the page.
        
        Returns:
            Combined list of all clickable elements
        """
        clickables = []
        
        # Tags that are typically clickable
        clickable_tags = ["button", "a", "input[type='submit']", "input[type='button']"]
        
        for tag_selector in clickable_tags:
            for tag in self.soup.select(tag_selector):
                text = tag.get_text(strip=True)
                clickables.append({
                    "tag": tag.name,
                    "text": text,
                    "class": tag.get("class"),
                    "id": tag.get("id"),
                    "selector": self._generate_selector(tag)
                })
        
        # Add menu items
        clickables.extend(self.get_menu_items())
        
        return clickables

    def _generate_selector(self, tag) -> str:
        """
        Generate a CSS selector for an element.
        
        Args:
            tag: BeautifulSoup tag element
            
        Returns:
            CSS selector string
        """
        if tag.get("id"):
            return f"#{tag.get('id')}"
        elif tag.get("name"):
            return f"{tag.name}[name='{tag.get('name')}']"
        elif tag.name == "input" and tag.get("placeholder"):
            return f"input[placeholder='{tag.get('placeholder')}']"
        elif tag.get_text(strip=True):
            text = tag.get_text(strip=True)[:30]  # Limit text length
            return f"{tag.name}:is(:has-text('{text}'), :text('{text}'))"
        else:
            # Fallback to tag selector
            return tag.name
