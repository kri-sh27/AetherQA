import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from typing import Dict, List, Set, Any
import re
from collections import Counter

class RealWebAnalyzer:
    """Web analyzer using requests + BeautifulSoup (no Playwright needed)"""
    
    async def analyze(self, url: str, depth: int = 2) -> Dict[str, Any]:
        """Analyze website using requests only"""
        
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract comprehensive data
            result = {
                'url': url,
                'status_code': response.status_code,
                'response_time_ms': response.elapsed.total_seconds() * 1000,
                'html_size': len(response.content),
                'title': soup.title.string if soup.title else 'No title',
                'method': 'requests_only'
            }
            
            # Extract forms
            forms = []
            for form in soup.find_all('form'):
                form_data = {
                    'action': form.get('action', ''),
                    'method': form.get('method', 'get'),
                    'id': form.get('id', ''),
                    'inputs': []
                }
                
                for input_field in form.find_all(['input', 'select', 'textarea']):
                    input_info = {
                        'type': input_field.get('type', 'text'),
                        'name': input_field.get('name', ''),
                        'id': input_field.get('id', ''),
                        'placeholder': input_field.get('placeholder', ''),
                        'required': input_field.get('required') is not None,
                        'disabled': input_field.get('disabled') is not None,
                        'value': input_field.get('value', '')
                    }
                    
                    # Additional validation attributes
                    if input_field.get('pattern'):
                        input_info['pattern'] = input_field.get('pattern')
                    if input_field.get('minlength'):
                        input_info['minlength'] = input_field.get('minlength')
                    if input_field.get('maxlength'):
                        input_info['maxlength'] = input_field.get('maxlength')
                    if input_field.get('min'):
                        input_info['min'] = input_field.get('min')
                    if input_field.get('max'):
                        input_info['max'] = input_field.get('max')
                    
                    form_data['inputs'].append(input_info)
                
                forms.append(form_data)
            
            result['forms'] = forms
            result['total_forms'] = len(forms)
            result['total_inputs'] = sum(len(f['inputs']) for f in forms)
            
            # Extract buttons
            buttons = []
            for button in soup.find_all(['button', 'input']):
                if button.get('type') in ['submit', 'button', None] or button.name == 'button':
                    buttons.append({
                        'text': button.get_text(strip=True)[:50],
                        'type': button.get('type', 'button'),
                        'id': button.get('id', ''),
                        'class': ' '.join(button.get('class', [])),
                        'disabled': button.get('disabled') is not None
                    })
            
            result['buttons'] = buttons
            result['total_buttons'] = len(buttons)
            
            # Extract all links
            all_links = soup.find_all('a', href=True)
            internal_links = []
            external_links = []
            base_domain = urlparse(url).netloc
            
            for link in all_links:
                href = link.get('href')
                if href.startswith('http'):
                    if base_domain in href:
                        internal_links.append(href)
                    else:
                        external_links.append(href)
                elif href.startswith('/'):
                    internal_links.append(urljoin(url, href))
            
            result['internal_links'] = len(set(internal_links))
            result['external_links'] = len(set(external_links))
            result['total_links'] = len(all_links)
            
            # Detect technology stack
            result['tech_stack'] = self._detect_technology(soup, response.text)
            
            # Extract API endpoints from JavaScript and links
            result['api_endpoints'] = self._extract_api_endpoints(response.text, url)
            
            # Check for meta tags and SEO
            result['meta_tags'] = self._extract_meta_tags(soup)
            
            # Check for responsive design indicators
            result['responsive_indicators'] = self._check_responsive(soup)
            
            # Extract JavaScript files
            scripts = soup.find_all('script', src=True)
            result['external_scripts'] = len(scripts)
            
            # Extract CSS files
            css = soup.find_all('link', rel='stylesheet')
            result['external_stylesheets'] = len(css)
            
            return result
            
        except requests.RequestException as e:
            return {
                'error': str(e),
                'url': url,
                'method': 'requests_failed'
            }
    
    def _detect_technology(self, soup: BeautifulSoup, html: str) -> List[str]:
        """Detect technology stack"""
        technologies = []
        html_lower = html.lower()
        
        # JavaScript frameworks
        if 'react' in html_lower or 'reactroot' in html_lower or '_next' in html_lower:
            technologies.append('React/Next.js')
        if 'vue' in html_lower or 'data-v-' in html_lower:
            technologies.append('Vue.js')
        if 'angular' in html_lower or 'ng-app' in html_lower:
            technologies.append('Angular')
        if 'jquery' in html_lower:
            technologies.append('jQuery')
        
        # CSS frameworks
        if 'bootstrap' in html_lower:
            technologies.append('Bootstrap')
        if 'tailwind' in html_lower:
            technologies.append('Tailwind CSS')
        if 'foundation' in html_lower:
            technologies.append('Foundation')
        if 'bulma' in html_lower:
            technologies.append('Bulma')
        
        # CMS
        if 'wp-content' in html_lower or 'wordpress' in html_lower:
            technologies.append('WordPress')
        if 'drupal' in html_lower:
            technologies.append('Drupal')
        if 'joomla' in html_lower:
            technologies.append('Joomla')
        
        # E-commerce
        if 'shopify' in html_lower:
            technologies.append('Shopify')
        if 'woocommerce' in html_lower:
            technologies.append('WooCommerce')
        if 'magento' in html_lower:
            technologies.append('Magento')
        
        return technologies if technologies else ['Standard HTML/CSS/JS']
    
    def _extract_api_endpoints(self, html: str, base_url: str) -> List[str]:
        """Extract potential API endpoints from HTML"""
        endpoints = set()
        
        # Common API patterns
        patterns = [
            r'["\'](/api/[^"\']+)["\']',
            r'["\'](/v\d+/[^"\']+)["\']',
            r'["\'](/graphql)["\']',
            r'["\'](/rest/[^"\']+)["\']',
            r'["\'](https?://[^"\']*api[^"\']+)["\']',
            r'["\'](https?://[^"\']*\.json)["\']',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, html, re.IGNORECASE)
            for match in matches:
                if match.startswith('http'):
                    endpoints.add(match)
                else:
                    endpoints.add(urljoin(base_url, match))
        
        return list(endpoints)[:20]
    
    def _extract_meta_tags(self, soup: BeautifulSoup) -> Dict:
        """Extract important meta tags"""
        meta_tags = {}
        
        for meta in soup.find_all('meta'):
            name = meta.get('name', meta.get('property', ''))
            if name:
                content = meta.get('content', '')
                if 'viewport' in name.lower():
                    meta_tags['viewport'] = content
                elif 'description' in name.lower():
                    meta_tags['description'] = content[:100]
                elif 'keywords' in name.lower():
                    meta_tags['keywords'] = content[:100]
        
        return meta_tags
    
    def _check_responsive(self, soup: BeautifulSoup) -> Dict:
        """Check for responsive design indicators"""
        responsive = {
            'has_viewport_meta': False,
            'has_media_queries': False,
            'mobile_friendly': False
        }
        
        # Check for viewport meta tag
        viewport = soup.find('meta', attrs={'name': 'viewport'})
        if viewport:
            responsive['has_viewport_meta'] = True
            content = viewport.get('content', '')
            responsive['viewport_content'] = content
        
        # Check for media queries in style tags
        style_tags = soup.find_all('style')
        for style in style_tags:
            if style.string and '@media' in style.string:
                responsive['has_media_queries'] = True
                break
        
        return responsive