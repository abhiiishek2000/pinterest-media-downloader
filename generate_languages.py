# generate_translations.py - Script to generate language-specific HTML files

import os
import re
from translations import translations, get_translation

def generate_language_html(lang_code, base_html_path='templates/index.html'):
    """Generate translated HTML file for a specific language"""
    
    # Read base HTML file
    try:
        with open(base_html_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
    except FileNotFoundError:
        print(f"❌ Base HTML file not found: {base_html_path}")
        return False
    
    # Get translations for this language
    trans = translations.get(lang_code, translations['en'])
    
    # Replace text content with translations
    replacements = {
        # Meta tags
        r'<title>Pinterest Video Downloader[^<]*</title>': 
            f'<title>{trans["hero_title"]} – {trans["site_name"]}</title>',
        
        # Hero section
        r'<h1><span class="text-danger">Pinterest</span> Video Downloader</h1>':
            f'<h1><span class="text-danger">Pinterest</span> {trans["tagline"]}</h1>',
        
        # Badges
        r'<span class="custom-badge me-2">Images</span>':
            f'<span class="custom-badge me-2">{trans["badge_images"]}</span>',
        r'<span class="custom-badge me-2">Videos</span>':
            f'<span class="custom-badge me-2">{trans["badge_videos"]}</span>',
        r'<span class="custom-badge">GIF</span>':
            f'<span class="custom-badge">{trans["badge_gif"]}</span>',
        
        # Info badges
        r'<span class="badge me-2">No Login</span>':
            f'<span class="badge me-2">{trans["badge_no_login"]}</span>',
        r'<span class="badge me-2">HD Downloads</span>':
            f'<span class="badge me-2">{trans["badge_hd"]}</span>',
        r'<span class="badge">100% Free</span>':
            f'<span class="badge">{trans["badge_free"]}</span>',
        
        # Input placeholder
        r'placeholder="Paste Pinterest link here\.\.\."':
            f'placeholder="{trans["placeholder"]}"',
        
        # Buttons
        r'<button class="download-btn" onclick="extractMedia\(\)">Search</button>':
            f'<button class="download-btn" onclick="extractMedia()">{trans["btn_search"]}</button>',
        r'<p>Processing\.\.\.</p>':
            f'<p>{trans["processing"]}</p>',
        
        # Navigation
        r'<a class="nav-link" href="#hero">Home</a>':
            f'<a class="nav-link" href="#hero">{trans["nav_home"]}</a>',
        r'<a class="nav-link" href="#how-to">How To</a>':
            f'<a class="nav-link" href="#how-to">{trans["nav_how_to"]}</a>',
        r'<a class="nav-link" href="#features">Features</a>':
            f'<a class="nav-link" href="#features">{trans["nav_features"]}</a>',
        
        # How to section
        r'<h2 class="fw-bold mb-3">How to <span class="text-danger">Download Pinterest Video</span></h2>':
            f'<h2 class="fw-bold mb-3">{trans["how_to_title"]}</h2>',
        r'<p class="lead text-muted">Simple 3-step process to download any Pinterest content</p>':
            f'<p class="lead text-muted">{trans["how_to_subtitle"]}</p>',
        
        # Steps
        r'<h5 class="fw-bold">Copy Pinterest Link</h5>':
            f'<h5 class="fw-bold">{trans["step1_title"]}</h5>',
        r'<p class="text-muted">Open Pinterest and copy the URL of the video, photo, or GIF you want to download</p>':
            f'<p class="text-muted">{trans["step1_desc"]}</p>',
        r'<h5 class="fw-bold">Paste & Search</h5>':
            f'<h5 class="fw-bold">{trans["step2_title"]}</h5>',
        r'<p class="text-muted">Paste the link in the box above and click the Search button</p>':
            f'<p class="text-muted">{trans["step2_desc"]}</p>',
        r'<h5 class="fw-bold">Download & Enjoy</h5>':
            f'<h5 class="fw-bold">{trans["step3_title"]}</h5>',
        r'<p class="text-muted">Click Download Now button and save to your device instantly</p>':
            f'<p class="text-muted">{trans["step3_desc"]}</p>',
        
        # Features section
        r'<h2 class="fw-bold mb-3">Why Choose <span class="text-danger">PintMediaSaver</span>\?</h2>':
            f'<h2 class="fw-bold mb-3">{trans["features_title"]}</h2>',
        r'<p class="lead text-muted">Fast, free, and reliable Pinterest video downloader with powerful features</p>':
            f'<p class="lead text-muted">{trans["features_subtitle"]}</p>',
        
        # Feature cards
        r'<h5 class="fw-bold">100% Free & Unlimited</h5>\s*<p class="text-muted">Download unlimited videos without any restrictions or hidden charges</p>':
            f'<h5 class="fw-bold">{trans["feature1_title"]}</h5><p class="text-muted">{trans["feature1_desc"]}</p>',
        r'<h5 class="fw-bold">No Watermark</h5>\s*<p class="text-muted">Get clean videos without any watermarks - exactly as on Pinterest</p>':
            f'<h5 class="fw-bold">{trans["feature2_title"]}</h5><p class="text-muted">{trans["feature2_desc"]}</p>',
        r'<h5 class="fw-bold">HD Quality</h5>\s*<p class="text-muted">Download in original quality including HD, 1080p, and 4K</p>':
            f'<h5 class="fw-bold">{trans["feature3_title"]}</h5><p class="text-muted">{trans["feature3_desc"]}</p>',
        r'<h5 class="fw-bold">Lightning Fast</h5>\s*<p class="text-muted">Quick processing and instant downloads in seconds</p>':
            f'<h5 class="fw-bold">{trans["feature4_title"]}</h5><p class="text-muted">{trans["feature4_desc"]}</p>',
        r'<h5 class="fw-bold">No Registration</h5>\s*<p class="text-muted">Use instantly without signing up or logging in</p>':
            f'<h5 class="fw-bold">{trans["feature5_title"]}</h5><p class="text-muted">{trans["feature5_desc"]}</p>',
        r'<h5 class="fw-bold">All Devices</h5>\s*<p class="text-muted">Works on iPhone, Android, Mac, PC - any device!</p>':
            f'<h5 class="fw-bold">{trans["feature6_title"]}</h5><p class="text-muted">{trans["feature6_desc"]}</p>',
    }
    
    # Apply replacements
    for pattern, replacement in replacements.items():
        html_content = re.sub(pattern, replacement, html_content, flags=re.IGNORECASE)
    
    # Update language dropdown to show active language
    lang_names = {
        'en': 'English', 'ar': 'العربية', 'de': 'Deutsch', 'es': 'Español',
        'fr': 'Français', 'id': 'Bahasa Indonesia', 'it': 'Italiano',
        'nl': 'Nederlands', 'pl': 'Polski', 'pt': 'Português',
        'ru': 'Русский', 'tr': 'Türkçe', 'vi': 'Tiếng Việt',
        'zh': '中文', 'ja': '日本語', 'ko': '한국어', 'hi': 'हिन्दी'
    }
    
    current_lang_name = lang_names.get(lang_code, 'English')
    html_content = re.sub(
        r'<svg xmlns="http://www\.w3\.org/2000/svg"[^>]*>.*?</svg>\s*English',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" fill="currentColor" viewBox="0 0 16 16"><path d="M4.545 6.714 4.11 8H3l1.862-5h1.284L8 8H6.833l-.435-1.286zm1.634-.736L5.5 3.956h-.049l-.679 2.022z"/><path d="M0 2a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v3h3a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-3H2a2 2 0 0 1-2-2zm2-1a1 1 0 0 0-1 1v7a1 1 0 0 0 1 1h7a1 1 0 0 0 1-1V2a1 1 0 0 0-1-1zm7.138 9.995q.289.451.63.846c-.748.575-1.673 1.001-2.768 1.292.178.217.451.635.555.867 1.125-.359 2.08-.844 2.886-1.494.777.665 1.739 1.165 2.93 1.472.133-.254.414-.673.629-.89-1.125-.253-2.057-.694-2.82-1.284.681-.747 1.222-1.651 1.621-2.757H14V8h-3v1.047h.765c-.318.844-.74 1.546-1.272 2.13a6 6 0 0 1-.415-.492 2 2 0 0 1-.94.31"/></svg>\n                        {current_lang_name}',
        html_content,
        flags=re.DOTALL
    )
    
    # Update active dropdown item
    html_content = re.sub(
        f'<a class="dropdown-item active" href="/{lang_code}">',
        f'<a class="dropdown-item active" href="/{lang_code}">',
        html_content
    )
    
    # Remove active from other languages and add to current
    html_content = re.sub(r'<a class="dropdown-item active"', '<a class="dropdown-item"', html_content)
    html_content = re.sub(
        f'<a class="dropdown-item" href="/{lang_code}">',
        f'<a class="dropdown-item active" href="/{lang_code}">',
        html_content
    )
    
    # Update hreflang and canonical
    html_content = re.sub(
        r'<link rel="canonical" href="https://pintmediasaver\.com">',
        f'<link rel="canonical" href="https://pintmediasaver.com/{lang_code}">',
        html_content
    )
    
    # Update html lang attribute
    html_content = re.sub(
        r'<html lang="en">',
        f'<html lang="{lang_code}">',
        html_content
    )
    
    # Create language-specific directory
    lang_dir = f'templates/{lang_code}'
    os.makedirs(lang_dir, exist_ok=True)
    
    # Write translated HTML file
    output_path = f'{lang_dir}/index.html'
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"✅ Generated: {output_path}")
        return True
    except Exception as e:
        print(f"❌ Error writing {output_path}: {e}")
        return False


def generate_all_languages():
    """Generate HTML files for all supported languages"""
    print("\n" + "=" * 60)
    print("🌍 Generating Language-Specific HTML Files")
    print("=" * 60 + "\n")
    
    success_count = 0
    total_count = len(translations)
    
    for lang_code in translations.keys():
        if lang_code == 'en':
            print(f"⏭️  Skipping English (base template)")
            continue
        
        if generate_language_html(lang_code):
            success_count += 1
    
    print("\n" + "=" * 60)
    print(f"✅ Successfully generated {success_count}/{total_count-1} language files")
    print("=" * 60 + "\n")


if __name__ == '__main__':
    generate_all_languages()