# -*- coding: utf-8 -*-

from odoo import http
from odoo.http import request, Response
import json

import odoo

import requests

from werkzeug.utils import redirect

import logging
_logger = logging.getLogger(__name__)

from odoo.addons.website.controllers.main import Website

from odoo.addons.portal.controllers.portal import CustomerPortal

from random import choice

import random

from datetime import datetime, timedelta, time

import os

import textwrap

import feedparser
import json
from time import mktime

"""
class Website(Website):
    @http.route('/', type='http', auth="public", website=True)
    def index(self, **kw):
        super(Website, self).index(**kw)
        return http.request.render('website_pinetwork_odoo.mainpage', {})
"""

"""
winner_domain = [('unblocked_datetime', '>=', datetime.now() - timedelta(days=30)), ('points_chess', '>=', 20), ('points_sudoku', '>', 18), ('points_snake', '>', 20), ('points', '>', 200)]
winner_chess_domain = [('unblocked_datetime', '>=', datetime.now() - timedelta(days=30)), ('points_chess', '>=', 20)]
winner_sudoku_domain = [('unblocked_datetime', '>=', datetime.now() - timedelta(days=30)), ('points_sudoku', '>', 18)]
winner_snake_domain = [('unblocked_datetime', '>=', datetime.now() - timedelta(days=30)), ('points_snake', '>', 20)]
leaders_domain = [('unblocked_datetime', '>=', datetime.now() - timedelta(days=30))]
"""

class CustomerPortalInherit(CustomerPortal):
    @http.route('/my/security', type='http', auth='user', website=True, methods=['GET', 'POST'], csrf=False)
    def security(self, **post):
        return request.redirect('/')

class PiNetworkBaseController(http.Controller):
    
    def get_amazon_affiliate_code(self):
        return 'latinchain09-20'
    
    def leaders_domain_def(self):
        winner_domain = [('unblocked_datetime', '>=', datetime.now() - timedelta(days=30)), ('points_chess', '>=', 20), ('points_sudoku', '>', 18), ('points_snake', '>', 20), ('points', '>', 200)]
        winner_chess_domain = [('unblocked_datetime', '>=', datetime.now() - timedelta(days=30)), ('points_chess', '>=', 20)]
        winner_sudoku_domain = [('unblocked_datetime', '>=', datetime.now() - timedelta(days=30)), ('points_sudoku', '>', 18)]
        winner_snake_domain = [('unblocked_datetime', '>=', datetime.now() - timedelta(days=30)), ('points_snake', '>', 20)]
        leaders_domain = [('unblocked_datetime', '>=', datetime.now() - timedelta(days=30))]
        
        return {'winner_domain': winner_domain, 'winner_chess_domain': winner_chess_domain, 'winner_sudoku_domain': winner_sudoku_domain, 'winner_snake_domain': winner_snake_domain, 'leaders_domain': leaders_domain}
    
    @http.route('/mainpage', type='http', auth="public", website=True, csrf=False)
    def index(self, **kw):
                    
        return http.request.render('website_pinetwork_odoo.mainpage')
    
    @http.route('/example', type='http', auth="public", website=True, csrf=False)
    def example(self, **kw):
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_first_app')])
        
        if len(admin_app_list) == 0:
            sandbox = False
        else:
            sandbox = admin_app_list[0].sandbox
        
        return http.request.render('website_pinetwork_odoo.example', {'sandbox': sandbox})
        
    @http.route('/points-latin-daily-total', type='http', auth="public", website=True, csrf=False)
    def points_latin_daily_total(self, **kw):
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            points_latin_daily_total = 0
            
            response_result = f"""
                                Current datetime: {datetime.now()}
                                Points Latin by Ads Daily Total = {points_latin_daily_total}
                            """
        else:
            points_latin_daily_total = admin_app_list[0].points_latin_daily_total_notcomputed
        
            pi_user_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', admin_app_list[0].pi_main_user.pi_user_code)])
            
            if len(pi_user_list) == 0:
                points_latin_daily_oneuser = 0
            else:
                points_latin_daily_oneuser = pi_user_list[0].points_latin_daily
            
            response_result = f"""
                                    Current datetime: {datetime.now()} UTC
                                    Points Latin by Ads Daily Total = {points_latin_daily_total}
                                    Points Latin by Ads Daily for Admin User = {points_latin_daily_oneuser}
                            """
        
        response_result = textwrap.dedent(response_result).strip()
        
        headers = {'Content-Type': 'text; charset=UTF-8'}
        return Response(response_result, headers=headers)
        
    @http.route('/api-docs/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def api_external_docs(self, **kw):
        return http.request.redirect('https://github.com/rockcesar/LatinChainDevelops/tree/master/docs')
    
    @http.route('/mainnet/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def latinchain_mainnet(self, **kw):
        return http.request.redirect('https://latinchain.pinet.com')
    
    @http.route('/testnet/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def latinchain_testnet(self, **kw):
        return http.request.redirect('https://latinchaintest9869.pinet.com')
        
    @http.route('/odoo-tech-course/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def odoo_technical_course(self, **kw):
        return http.request.redirect('https://www.udemy.com/course/odoo-14-technical-training-en-espanol/?referralCode=1229BD4F262C09869DB2')
    
    @http.route('/piapps-course/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def piapps_course(self, **kw):
        return http.request.redirect('https://www.udemy.com/course/learn-how-to-develop-a-pi-app-on-the-pi-network/?referralCode=ADD5DE357007E267B364')
    
    @http.route(['/google-ai-course/', '/ai-master-course/'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def google_ai_course(self, **kw):
        return http.request.redirect('https://www.udemy.com/course/mastering-google-gemini-ai-y-notebooklm/?referralCode=BF9048D7098324B1F14D')
    
    @http.route('/english-course/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def english_course(self, **kw):
        return http.request.redirect('https://www.udemy.com/course/aprende-ingles-practico-hoy-mismo-con-ia/?referralCode=D67C6EEEA0A577E2C2CF')
    
    @http.route('/brand-course/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def brand_course(self, **kw):
        return http.request.redirect('https://www.udemy.com/course/como-crear-tu-marca-personal-by-cesar-opensource-expert/?referralCode=755FB82D3B05FA01F3D5')
    
    @http.route('/websec-linux-course/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def websec_linux_course(self, **kw):
        return http.request.redirect('https://www.udemy.com/course/curso-de-seguridad-web-y-gnulinux/?referralCode=A4361CB0DF704A463430')
    
    @http.route(['/latin-store/', '/latin-store/latin-pullover/'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def latin_store(self, **kw):
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/latin-store/']:
            return http.request.redirect('https://app.amazecommerce.com/shop/cesar-opensource-fans-store')
        elif accessed_path in ['/latin-store/latin-pullover/']:
            return http.request.redirect('https://app.amazecommerce.com/shop/cesar-opensource-fans-store/cesar-opensource-latinchain-hoodie1')
    
    @http.route(['/odoo-tech-book/', '/odoo-tech-book/paperback', '/odoo-tech-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def odoo_technical_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/odoo-tech-book/', '/odoo-tech-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0DJX718Q2' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/odoo-tech-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0DJVY51LS' + '?tag=' + amazon_aff_code)
    
    @http.route(['/piapps-book/', '/piapps-book/paperback', '/piapps-book/ebook', '/piapps-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def piapps_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/piapps-book/', '/piapps-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0DK4N3XTB' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/piapps-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0DK3NJ23V' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/piapps-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HMFFKM4J' + '?tag=' + amazon_aff_code)
    
    @http.route(['/ml-piapps-book/', '/ml-piapps-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def mercado_libre_piapps_book(self, **kw):
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/ml-piapps-book/', '/ml-piapps-book/ebook']:
            return http.request.redirect('https://articulo.mercadolibre.com.ve/MLV-995655386-5-realidades-sobre-pi-network-para-programadores-cesar-c-_JM')
    
    @http.route(['/ml-traveling-book/', '/ml-traveling-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def mercado_libre_traveling_book(self, **kw):
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/ml-traveling-book/', '/ml-traveling-book/ebook']:
            return http.request.redirect('https://articulo.mercadolibre.com.ve/MLV-995513636-realidades-impactantes-del-mundo-cesar-cordero-2026-_JM')
    
    @http.route(['/ai-master-book/', '/ai-master-book/paperback', '/ai-master-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def ai_master_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/ai-master-book/', '/ai-master-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0G4H6W7PX' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/ai-master-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0G4GZMTND' + '?tag=' + amazon_aff_code)
    
    @http.route(['/sudoku-book/', '/sudoku-book/paperback', '/sudoku-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def sudoku_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/sudoku-book/', '/sudoku-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0G4L8YGY3' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/sudoku-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0G4L9T3J5' + '?tag=' + amazon_aff_code)
    
    @http.route(['/english-book/', '/english-book/paperback', '/english-book/ebook', '/english-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def english_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/english-book/', '/english-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0F79L26F6' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/english-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0F7792QFW' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/english-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HK9QJ7FS' + '?tag=' + amazon_aff_code)
    
    @http.route(['/english-workbook/', '/english-workbook/paperback', '/english-workbook/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def english_workbook(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/english-workbook/', '/english-workbook/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0GM9SKH13' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/english-workbook/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0GL3B3WVS' + '?tag=' + amazon_aff_code)
    
    @http.route(['/dev-book/', '/dev-book/paperback', '/dev-book/ebook', '/dev-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def dev_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/dev-book/', '/dev-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0GCNQ5TJJ' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/dev-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0GCNT449Q' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/dev-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0GCNVNLQJ' + '?tag=' + amazon_aff_code)
    
    @http.route(['/quantum-book/', '/quantum-book/paperback', '/quantum-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def quantum_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/quantum-book/', '/quantum-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0GFK2VL31' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/quantum-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0GFGTML2P' + '?tag=' + amazon_aff_code)
    
    @http.route(['/brand-book/', '/brand-book/paperback', '/brand-book/ebook', '/brand-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def brand_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/brand-book/', '/brand-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0F7G4RV6Y' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/brand-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0F79N2ZWQ' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/brand-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HPGFH2BJ' + '?tag=' + amazon_aff_code)
    
    @http.route(['/history-ven-book/', '/history-ven-book/paperback', '/history-ven-book/ebook', '/history-ven-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def history_ven_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/history-ven-book/', '/history-ven-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HGGXFLJ1' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/history-ven-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HGH1V2JT' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/history-ven-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HGHPHPBY' + '?tag=' + amazon_aff_code)
    
    @http.route(['/dialectic-book/', '/dialectic-book/paperback', '/dialectic-book/ebook', '/dialectic-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def dialectic_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/dialectic-book/', '/dialectic-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HPJRXYWQ' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/dialectic-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HPHZ9YZ3' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/dialectic-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HPJK4T21' + '?tag=' + amazon_aff_code)
    
    @http.route(['/free-book/', '/free-book/paperback', '/free-book/ebook', '/free-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def free_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/free-book/', '/free-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HPKRS1X4' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/free-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HPJPRG62' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/free-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQ3VP19V' + '?tag=' + amazon_aff_code)
    
    @http.route(['/rich-book/', '/rich-book/paperback', '/rich-book/ebook', '/rich-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def rich_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/rich-book/', '/rich-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQ8KG3JJ' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/rich-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQ8WM3CD' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/rich-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQ8Q533Z' + '?tag=' + amazon_aff_code)
            
    @http.route(['/richv2-book/', '/richv2-book/paperback', '/richv2-book/ebook', '/richv2-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def richv2_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/richv2-book/', '/richv2-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQDVRZ58' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/richv2-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQD4L94N' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/richv2-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQXKYKV4' + '?tag=' + amazon_aff_code)
    
    @http.route(['/richv3-book/', '/richv3-book/paperback', '/richv3-book/ebook', '/richv3-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def richv3_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/richv3-book/', '/richv3-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQYB8MGK' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/richv3-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQXWG6PK' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/richv3-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQXN42MX' + '?tag=' + amazon_aff_code)
            
    @http.route(['/python-book/', '/python-book/paperback', '/python-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def python_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/python-book/', '/python-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQYD7CP8' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/python-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HQY8QQ8V' + '?tag=' + amazon_aff_code)
        #elif accessed_path in ['/python-book/hardcover']:
        #    return http.request.redirect('https://www.amazon.com/dp/B0HQXN42MX' + '?tag=' + amazon_aff_code)
    
    @http.route(['/javascript-book/', '/javascript-book/paperback', '/javascript-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def javascript_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/javascript-book/', '/javascript-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HRSC1W22' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/javascript-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HRS4GBS1' + '?tag=' + amazon_aff_code)
    
    @http.route(['/c-cpp-book/', '/c-cpp-book/paperback', '/c-cpp-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def c_cpp_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/c-cpp-book/', '/c-cpp-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HRS9LQKR' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/c-cpp-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HRS6DM6S' + '?tag=' + amazon_aff_code)
    
    @http.route(['/php-book/', '/php-book/paperback', '/php-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def php_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/php-book/', '/php-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HSLQ926C' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/php-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HSKDR315' + '?tag=' + amazon_aff_code)
    
    @http.route(['/java-book/', '/java-book/paperback', '/java-book/ebook', '/java-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def java_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/java-book/', '/java-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HSM49VQG' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/java-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HSLL9K2L' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/java-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HSM29TXB' + '?tag=' + amazon_aff_code)
    
    @http.route(['/html5-book/', '/html5-book/paperback', '/html5-book/ebook', '/html5-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def html5_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/html5-book/', '/html5-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HT8ST85X' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/html5-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0H12FWLNY' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/html5-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HT8W567F' + '?tag=' + amazon_aff_code)
    
    @http.route(['/sql-book/', '/sql-book/paperback', '/sql-book/ebook', '/sql-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def sql_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/sql-book/', '/sql-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HT8YSRQS' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/sql-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HF58HW27' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/sql-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HT94VMJ7' + '?tag=' + amazon_aff_code)
    
    @http.route(['/deepseek-book/', '/deepseek-book/paperback', '/deepseek-book/ebook', '/deepseek-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def deepseek_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/deepseek-book/', '/deepseek-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HV2FKBPW' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/deepseek-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HTXYJ9FB' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/deepseek-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HV29PZ9Z' + '?tag=' + amazon_aff_code)
    
    @http.route(['/aiprompt-book/', '/aiprompt-book/paperback', '/aiprompt-book/ebook', '/aiprompt-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def aiprompt_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/aiprompt-book/', '/aiprompt-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HV29B1TX' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/aiprompt-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HV2G2SFR' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/aiprompt-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HV2M2WV1' + '?tag=' + amazon_aff_code)
    
    @http.route(['/bstocks-book/', '/bstocks-book/paperback', '/bstocks-book/ebook', '/bstocks-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def bstocks_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/bstocks-book/', '/bstocks-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HJ8Q649H' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/bstocks-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0GX2YC5M7' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/bstocks-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HKPW2XXS' + '?tag=' + amazon_aff_code)
    
    @http.route(['/bitcoin-book/', '/bitcoin-book/paperback', '/bitcoin-book/ebook', '/bitcoin-book/hardcover'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def bitcoin_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/bitcoin-book/', '/bitcoin-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HJ99J7RX' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/bitcoin-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HJ91NRJN' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/bitcoin-book/hardcover']:
            return http.request.redirect('https://www.amazon.com/dp/B0HJ99FVB9' + '?tag=' + amazon_aff_code)
    
    @http.route(['/all-blockchains-book/', '/all-blockchains-book/paperback', '/all-blockchains-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def all_blockchains_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/all-blockchains-book/', '/all-blockchains-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0FL89BPL5' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/all-blockchains-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0FL53TJGV' + '?tag=' + amazon_aff_code)
    
    @http.route(['/all-ias-book/', '/all-ias-book/paperback', '/all-ias-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def all_ias_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/all-ias-book/', '/all-ias-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0FL2RHD7D' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/all-ias-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0FL1F2B33' + '?tag=' + amazon_aff_code)
    
    @http.route(['/all-biometrics-book/', '/all-biometrics-book/paperback', '/all-biometrics-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def all_biometrics_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/all-biometrics-book/', '/all-biometrics-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0DL45M8C4' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/all-biometrics-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0DL3DCHMT' + '?tag=' + amazon_aff_code)
    
    @http.route(['/websec-linux-book/', '/websec-linux-book/paperback', '/websec-linux-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def websec_linux_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/websec-linux-book/', '/websec-linux-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0HNTSGH7B' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/websec-linux-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0HNTPSBXG' + '?tag=' + amazon_aff_code)
        
    @http.route(['/collection-2025-book/', '/collection-2025-book/paperback', '/collection-2025-book/ebook'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def collection_2025_book(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        accessed_path = http.request.httprequest.path
        if accessed_path in ['/collection-2025-book/', '/collection-2025-book/paperback']:
            return http.request.redirect('https://www.amazon.com/dp/B0G4WK2WT7' + '?tag=' + amazon_aff_code)
        elif accessed_path in ['/collection-2025-book/ebook']:
            return http.request.redirect('https://www.amazon.com/dp/B0FPPVRGWG' + '?tag=' + amazon_aff_code)
        
    @http.route(['/books-collection/', '/books-collection-tech/'], type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def books_collection_tech(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        return http.request.redirect('https://www.amazon.com/dp/B0HXC7JPLX' + '?tag=' + amazon_aff_code)
        
    @http.route('/books-collection-personal/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def books_collection_personal(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        return http.request.redirect('https://www.amazon.com/dp/B0HXCCTH9Q' + '?tag=' + amazon_aff_code)
        
    @http.route('/books-collection-sci-fi/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def books_collectionsci_fi(self, **kw):
        amazon_aff_code = self.get_amazon_affiliate_code()
        
        return http.request.redirect('https://www.amazon.com/dp/B0F771VKRF' + '?tag=' + amazon_aff_code)
    
    @http.route('/listof-comics/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def listof_comics(self, **kw):
        
        return http.request.redirect('https://drive.google.com/embeddedfolderview?id=1hmMRriG3cDlj7yPtSIQs-f3D9q-isXJ4#list')
    
    @http.route('/listof-comics-tech/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def listof_comics_tech(self, **kw):
        
        return http.request.redirect('https://drive.google.com/file/d/1McitHHtc3RVhx4ijyurWL00aITmW_aeL/preview')
    
    @http.route('/listof-comics-japan/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def listof_comics_japan(self, **kw):
        
        return http.request.redirect('https://drive.google.com/file/d/1I7FR7EmbYUE9bYHvuFaEq918sVBt9alw/preview')
    
    @http.route('/listof-comics-korea/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def listof_comics_korea(self, **kw):
        
        return http.request.redirect('https://drive.google.com/file/d/1pRcRxukVIqQrJvWxvyiHGxlk-Lu-QT2b/preview')
    
    @http.route('/listof-comics-china/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def listof_comics_china(self, **kw):
        
        return http.request.redirect('https://drive.google.com/file/d/1Oa3BFgUYZaObyNA0jFbwSraTdybZSp_q/preview')
    
    @http.route('/listof-comics-vietnam/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def listof_comics_vietnam(self, **kw):
        
        return http.request.redirect('https://drive.google.com/file/d/1FqKVvGtov7x0rrfo0c3b_Gp7aDhI3KwP/preview')
    
    @http.route('/listof-comics-mayas/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def listof_comics_mayas(self, **kw):
        
        return http.request.redirect('https://drive.google.com/file/d/1ZXc6Vx_InGGwogZKl4wXJnGQIYUEO0lH/preview')
    
    @http.route('/listof-comics-venezuela/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def listof_comics_venezuela(self, **kw):
        
        return http.request.redirect('https://drive.google.com/file/d/1U7KvlC1vXeaRss-hZCAWYs8naTJMmMLo/preview')
    
    @http.route('/listof-comics-honduras/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def listof_comics_honduras(self, **kw):
        
        return http.request.redirect('https://drive.google.com/file/d/17ecl_Fa_vWggjD0oNcUGsWrU0TCKNgOk/preview')
    
    @http.route('/listof-comics-argentina/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def listof_comics_argentina(self, **kw):
        
        return http.request.redirect('https://drive.google.com/file/d/1x0I_ueLCcdosFt11zG6pZCqenNtSfPGs/preview')
        
    @http.route('/spring-store/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def spring_store(self, **kw):
        return http.request.redirect('https://shop.latin-chain.com')
    
    @http.route('/boost-rank/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def boost_rank(self, **kw):
        return http.request.redirect('https://ecosystem.pinet.com/apps/62e0897afd5e7a022ac34e5a')
        
    @http.route('/join-mexc/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def join_mexc(self, **kw):
        return http.request.redirect('https://www.mexc.com/acquisition/custom-sign-up?shareCode=mexc-latinchain')
    
    @http.route('/trade-pi-on-mexc/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def trade_pi_on_mexc(self, **kw):
        return http.request.redirect('https://www.mexc.com/exchange/Pi_USDT?shareCode=mexc-latinchain')
    
    @http.route('/youtube-store/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def youtube_store(self, **kw):
        return http.request.redirect('https://www.youtube.com/@rockcesar85/store')
        
    @http.route('/terms/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def latinchain_terms(self, **kw):
        return http.request.redirect('/blog/latinchain-blog-1/terms-of-service-6')
        
    @http.route('/privacy/', type='http', auth="public", website=True, methods=['GET'], csrf=False)
    def latinchain_privacy(self, **kw):
        return http.request.redirect('/blog/latinchain-blog-1/privacy-policy-5')
    
    @http.route('/api/get-external-winners', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def get_external_winners(self, **kw):

        """
        headers = {'Content-Type': 'application/json'}
        return Response(json.dumps({'result': True, 'pi_user_code': pi_users_list[0].pi_user_code,
                            'points': pi_users_list[0].points, 'points_chess': pi_users_list[0].points_chess, 
                            'points_sudoku': pi_users_list[0].points_sudoku,
                            'points_snake': pi_users_list[0].points_snake, 'points_datetime': str(pi_users_list[0].points_datetime) + " UTC",
                            'unblocked': pi_users_list[0].unblocked}), headers=headers)
        """
        
        app = request.env["admin.apps"].sudo().search([('app', 'in', ['auth_platform'])])
        
        if len(app) == 0:
            headers = {'Content-Type': 'application/json'}
            return Response(json.dumps({'result': False}), headers=headers)
        
        pi_winner_list = []
        for pi_user in app.pi_users_winners_ids:
            is_winner = False
            if pi_user.id in app.pi_users_winners_ids.ids:
                is_winner = True
            
            if not pi_user.unblocked_datetime:
                unblocked_datetime = ""
            else:
                unblocked_datetime = str(pi_user.unblocked_datetime) + " UTC"
            pi_winner_list.append({'pi_user_code': pi_user.pi_user_code,
                    'points': pi_user.points, 'points_chess': pi_user.points_chess, 
                    'points_sudoku': pi_user.points_sudoku,
                    'points_snake': pi_user.points_snake, 
                    'points_chess_max': pi_user.points_chess_last, 
                    'points_sudoku_max': pi_user.points_sudoku_last,
                    'points_snake_max': pi_user.points_snake_last,
                    'points_chess_wins': pi_user.points_chess_wins, 
                    'points_sudoku_wins': pi_user.points_sudoku_wins,
                    'points_snake_wins': pi_user.points_snake_wins, 
                    'points_latin': pi_user.points_latin, 'points_datetime': str(pi_user.points_datetime) + " UTC",
                    'unblocked': pi_user.unblocked, 'unblocked_datetime': str(unblocked_datetime), 
                    'days_available': pi_user.days_available,
                    'is_winner': is_winner})
        
        headers = {'Content-Type': 'application/json'}
        return Response(json.dumps({'result': True, 'pi_winner_list': pi_winner_list}), headers=headers)
    
    @http.route('/api/get-external-user', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def get_external_user(self, **kw):
        
        # Enable when Mainnet
        if 'HTTP_REFERER' in http.request.httprequest.environ and 'HTTP_HOST' in http.request.httprequest.environ:
            if http.request.httprequest.environ['HTTP_HOST'] == "latin-chain.com" and "https://radioforus.com" in http.request.httprequest.environ['HTTP_REFERER']:
                result = requests.post("https://test.latin-chain.com/api/get-external-user", kw)
                headers = {'Content-Type': 'application/json'}
                return Response(json.dumps(result.json()), headers=headers)
            elif http.request.httprequest.environ['HTTP_HOST'] == "test.latin-chain.com" and "https://mainnet.radioforus.com" in http.request.httprequest.environ['HTTP_REFERER']:
                result = requests.post("https://latin-chain.com/api/get-external-user", kw)
                headers = {'Content-Type': 'application/json'}
                return Response(json.dumps(result.json()), headers=headers)
        
        if 'pi_user_code' not in kw:
            headers = {'Content-Type': 'application/json'}
            return Response(json.dumps({'result': False}), headers=headers)
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        if len(pi_users_list) == 0:
            headers = {'Content-Type': 'application/json'}
            return Response(json.dumps({'result': False}), headers=headers)

        """
        headers = {'Content-Type': 'application/json'}
        return Response(json.dumps({'result': True, 'pi_user_code': pi_users_list[0].pi_user_code,
                            'points': pi_users_list[0].points, 'points_chess': pi_users_list[0].points_chess, 
                            'points_sudoku': pi_users_list[0].points_sudoku,
                            'points_snake': pi_users_list[0].points_snake, 'points_datetime': str(pi_users_list[0].points_datetime) + " UTC",
                            'unblocked': pi_users_list[0].unblocked}), headers=headers)
        """
        
        app = request.env["admin.apps"].sudo().search([('app', 'in', ['auth_platform'])])
        
        if len(app) == 0:
            headers = {'Content-Type': 'application/json'}
            return Response(json.dumps({'result': False}), headers=headers)
        
        is_winner = False
        if pi_users_list[0].id in app.pi_users_winners_ids.ids:
            is_winner = True
        
        headers = {'Content-Type': 'application/json'}
        
        if not pi_users_list[0].unblocked_datetime:
            unblocked_datetime = ""
        else:
            unblocked_datetime = str(pi_users_list[0].unblocked_datetime) + " UTC"
        return Response(json.dumps({'result': True, 'pi_user_code': pi_users_list[0].pi_user_code,
                            'points': pi_users_list[0].points, 'points_chess': pi_users_list[0].points_chess, 
                            'points_sudoku': pi_users_list[0].points_sudoku,
                            'points_snake': pi_users_list[0].points_snake,
                            'points_chess_max': pi_users_list[0].points_chess_last, 
                            'points_sudoku_max': pi_users_list[0].points_sudoku_last,
                            'points_snake_max': pi_users_list[0].points_snake_last,
                            'points_chess_wins': pi_users_list[0].points_chess_wins, 
                            'points_sudoku_wins': pi_users_list[0].points_sudoku_wins,
                            'points_snake_wins': pi_users_list[0].points_snake_wins, 
                            'points_latin': pi_users_list[0].points_latin, 'points_datetime': str(pi_users_list[0].points_datetime) + " UTC",
                            'unblocked': pi_users_list[0].unblocked, 'unblocked_datetime': str(unblocked_datetime), 
                            'days_available': pi_users_list[0].days_available,
                            'is_winner': is_winner}), headers=headers)
    
    @http.route('/get-user', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def get_user(self, **kw):
        
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
            
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        if len(pi_users_list) == 0:
            return json.dumps({'result': False})
        
        """
        if pi_users_list[0].pi_user_id != kw['pi_user_id']:
            _logger.info("not equeals pi_user_id")
            return json.dumps({'result': False})
        """
        
        apps_list = request.env["admin.apps"].sudo().search([('app', '=', "auth_platform")])
        
        if len(apps_list) == 0:
            return json.dumps({'result': False})
        
        passkey = ''.join([choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789%^*(-_=+)') for i in range(20)])
        
        #pi_users_list[0].sudo().write({'passkey': passkey})
        
        im_winner = False
        if pi_users_list[0].id in apps_list.pi_users_winners_ids.ids:
            im_winner = True
        
        im_winner_paid = False
        if pi_users_list[0].id in apps_list.pi_users_winners_paid_ids.ids:
            im_winner_paid = True
        
        if not pi_users_list[0].unblocked_datetime:
            unblocked_datetime = ""
        else:
            unblocked_datetime = str(pi_users_list[0].unblocked_datetime) + " UTC"
        
        if 'app_client' in kw:
            apps_list_temp = request.env["admin.apps"].sudo().search([('app', '=', kw['app_client'])])
            
            if len(apps_list_temp) > 0:
                apps_list = apps_list_temp
        
        udemy_course = apps_list[0].udemy_course
        
        pi_ad_seconds = apps_list[0].pi_ad_seconds
        pi_ad_max = apps_list[0].pi_ad_max
        pi_amount = apps_list[0].amount
        pi_amount_latin_pay = apps_list[0].amount_latin_pay
        
        #if pi_users_list[0].unblocked:
        #    pi_ad_seconds = 28800
        #    pi_ad_max = 480
        
        if not pi_users_list[0].pi_ad_datetime:
            show_pi_ad = True
            show_pi_ad_time = str(timedelta(seconds=pi_ad_seconds))
            #round(((pi_ad_seconds/3600)*60)/100,4)
        elif pi_users_list[0].pi_ad_datetime <= (datetime.now() - timedelta(seconds=pi_ad_seconds)):
            show_pi_ad = True
            show_pi_ad_time = str(timedelta(seconds=pi_ad_seconds))
            #round(((pi_ad_seconds/3600)*60)/100,4)
        else:
            show_pi_ad = False
            show_pi_ad_time = str(timedelta(seconds=pi_ad_seconds))
            #round(((pi_ad_seconds/3600)*60)/100,4)
            
        if not pi_users_list[0].pi_ad_datetime:
            if pi_users_list[0].pi_ad_counter >= pi_ad_max:
                pi_ad_new = False
            else:
                pi_ad_new = True
        elif pi_users_list[0].pi_ad_datetime >= (datetime.now() - timedelta(seconds=pi_ad_seconds)) and \
            pi_users_list[0].pi_ad_datetime <= datetime.now():
            if pi_users_list[0].pi_ad_counter >= pi_ad_max:
                pi_ad_new = False
            else:
                pi_ad_new = True
        else:
            pi_users_list[0].write({'pi_ad_counter': 0})
            pi_ad_new = True
        
        if pi_users_list[0].unblocked:
            if not pi_users_list[0].pi_ad_automatic:
                show_pi_ad = False
                
            pi_ad_automatic = False
            if not pi_users_list[0].pi_ad_automatic:
                pi_ad_automatic = False
            else:
                pi_ad_automatic = True
        else:
            pi_ad_automatic = True
        
        result_found = request.env["pi.transactions"].sudo().search([('action', '!=', 'complete'), ('action_type', '=', 'receive'), 
                                                                ('pi_user_id', '=', pi_users_list[0].pi_user_id)]).check_transactions_one_user()
        
        if pi_users_list[0].pi_user_referrer_id:
            referrer_code = pi_users_list[0].pi_user_referrer_id.pi_user_code
        else:
            referrer_code = ""
        
        if pi_users_list[0].pi_ad_datetime:
            resting_time = str((pi_users_list[0].pi_ad_datetime-(datetime.now() - timedelta(seconds=pi_ad_seconds)))).split(".")[0]
        else:
            resting_time = ""
        
        pi_ad_counter = pi_users_list[0].pi_ad_counter
        if pi_users_list[0].pi_ad_counter > pi_ad_max:
            pi_ad_counter = pi_ad_max
        
        #if apps_list[0].mainnet in ['Testnet OFF']:
        #    apps_list[0].sudo()._pay_onincomplete_a2u(pi_users_list[0])
            
        #request.env.cr.commit()
        
        return json.dumps({'result': True, 'pi_user_id': pi_users_list[0].pi_user_id, 'pi_user_code': pi_users_list[0].pi_user_code,
                            'points': pi_users_list[0].points, 
                            'points_chess_wins': pi_users_list[0].points_chess_wins, 
                            'points_sudoku_wins': pi_users_list[0].points_sudoku_wins,
                            'points_snake_wins': pi_users_list[0].points_snake_wins, 
                            'points_chess_last': pi_users_list[0].points_chess_last, 
                            'points_sudoku_last': pi_users_list[0].points_sudoku_last,
                            'points_snake_last': pi_users_list[0].points_snake_last, 
                            'points_chess': pi_users_list[0].points_chess, 
                            'points_sudoku': pi_users_list[0].points_sudoku,
                            'points_snake': pi_users_list[0].points_snake, 
                            'points_latin': pi_users_list[0].points_latin, 'points_datetime': str(pi_users_list[0].points_datetime) + " UTC",
                            'unblocked': pi_users_list[0].unblocked,
                            'unblocked_datetime': str(unblocked_datetime),
                            'days_available': pi_users_list[0].days_available,
                            'amount': pi_amount,
                            'amount_latin_pay': pi_amount_latin_pay,
                            'passkey': passkey,
                            'im_winner': im_winner, 'im_winner_paid': im_winner_paid, 
                            'pi_wallet_address': pi_users_list[0].pi_wallet_address,
                            'streaming_url': pi_users_list[0].streaming_url,
                            'referrer_code': referrer_code,
                            'complete_found': result_found['complete_found'],
                            'show_pi_ad': show_pi_ad,
                            'show_pi_ad_time': show_pi_ad_time,
                            'pi_ad_new': pi_ad_new,
                            'pi_ad_max': pi_ad_max,
                            'pi_ad_counter': pi_ad_counter,
                            'resting_time': resting_time,
                            'pi_ad_automatic': pi_ad_automatic,
                            'avatar_user': pi_users_list[0].avatar_user,
                            'avatar_user_url': pi_users_list[0].avatar_user_url,
                            'x2_game': pi_users_list[0].x2_game,
                            'iq_name': pi_users_list[0].iq_name,
                            'iq_result': pi_users_list[0].iq_result,
                            'iq_category': pi_users_list[0].iq_category,
                            'iq_date': str(pi_users_list[0].iq_date),
                            'user_tips': pi_users_list[0].user_tips,
                            'udemy_course': udemy_course
                            })
    
    @http.route('/set-pi-ad-datetime', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def set_pi_ad_datetime(self, **kw):
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        pi_ad_new = False
        if len(pi_users_list) == 0:
            return json.dumps({'result': False})
        else:
            
            values = {'pi_ad_datetime': datetime.now()}
            
            apps_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
            
            pi_ad_seconds = apps_list[0].pi_ad_seconds
            pi_ad_max = apps_list[0].pi_ad_max
            
            #if pi_users_list[0].unblocked:
            #    pi_ad_seconds = 28800
            #    pi_ad_max = 480
            
            if not pi_users_list[0].pi_ad_datetime:
                values.update({'pi_ad_datetime': datetime.now()})
                if pi_users_list[0].pi_ad_counter+1 >= pi_ad_max:
                    values.update({'pi_ad_counter': pi_users_list[0].pi_ad_counter+1})
                    pi_ad_new = False
                else:
                    values.update({'pi_ad_counter': pi_users_list[0].pi_ad_counter+1})
                    pi_ad_new = True
            elif pi_users_list[0].pi_ad_datetime >= (datetime.now() - timedelta(seconds=pi_ad_seconds)) and \
                pi_users_list[0].pi_ad_datetime <= datetime.now():
                if pi_users_list[0].pi_ad_counter+1 >= pi_ad_max:
                    values.update({'pi_ad_counter': pi_users_list[0].pi_ad_counter+1})
                    pi_ad_new = False
                else:
                    values.update({'pi_ad_counter': pi_users_list[0].pi_ad_counter+1})
                    pi_ad_new = True
            else:
                values.update({'pi_ad_datetime': datetime.now()})
                values.update({'pi_ad_counter': 1})
                
                if 1 >= pi_ad_max:
                    pi_ad_new = False
                else:
                    pi_ad_new = True
        
        #Uncomment in case of you want to save wallet address
        pi_users_list[0].sudo().write(values)
        
        return json.dumps({'result': True, 'pi_ad_new': pi_ad_new})
        
    @http.route('/set-pi-wallet', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def set_pi_wallet(self, **kw):
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        if len(pi_users_list) == 0:
            return json.dumps({'result': False})
        else:
            """
            if pi_users_list[0].pi_user_id != kw['pi_user_id']:
                _logger.info("not equeals pi_user_id")
                return json.dumps({'result': False})
            """
            
            if 'pi_wallet_address' not in kw:
                _logger.info("pi_wallet_address not present")
                return json.dumps({'result': False})
            values = {'pi_wallet_address': kw['pi_wallet_address']}
        
        #Uncomment in case of you want to save wallet address
        #pi_users_list[0].sudo().write(values)
        
        return json.dumps({'result': True})
    
    @http.route('/set-streaming-url', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def set_streaming_url(self, **kw):
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        if len(pi_users_list) == 0:
            return json.dumps({'result': False})
        else:
            """
            if pi_users_list[0].pi_user_id != kw['pi_user_id']:
                _logger.info("not equeals pi_user_id")
                return json.dumps({'result': False})
            """
            
            if pi_users_list[0].unblocked == False:
                return json.dumps({'result': False})
            
            if 'streaming_url' not in kw:
                _logger.info("streaming_url not present")
                return json.dumps({'result': False})
            values = {'streaming_url': kw['streaming_url']}
        
        #Uncomment in case of you want to save wallet address
        pi_users_list[0].sudo().write(values)
        
        return json.dumps({'result': True})
    
    @http.route('/set-referrer-code', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def set_referrer_code(self, **kw):
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        if len(pi_users_list) == 0:
            return json.dumps({'result': False})
        else:
            """
            if pi_users_list[0].pi_user_id != kw['pi_user_id']:
                _logger.info("not equeals pi_user_id")
                return json.dumps({'result': False})
            """
            
            if pi_users_list[0].unblocked == False:
                return json.dumps({'result': False})
            
            if 'referrer_code' not in kw:
                _logger.info("referrer_code not present")
                return json.dumps({'result': False})
                
            if kw['referrer_code'] == kw['pi_user_code']:
                return json.dumps({'result': False})
                
            if kw['referrer_code'] == "":
                values = {'pi_user_referrer_id': False}
            else:
                pi_users_referrer_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['referrer_code'])])
                
                if len(pi_users_referrer_list) == 0:
                    return json.dumps({'result': False})
                    
                values = {'pi_user_referrer_id': pi_users_referrer_list[0].id}
        
        #Uncomment in case of you want to save wallet address
        pi_users_list[0].sudo().write(values)
        
        return json.dumps({'result': True})
    
    @http.route('/set-iq-result', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def set_iq_result(self, **kw):
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        if len(pi_users_list) == 0:
            return json.dumps({'result': False})
        else:
            """
            if pi_users_list[0].pi_user_id != kw['pi_user_id']:
                _logger.info("not equeals pi_user_id")
                return json.dumps({'result': False})
            """
            
            if float(kw['iq_result']) >= pi_users_list[0].iq_result:
                formatted_date = datetime.strptime(kw['iq_date'], "%Y-%m-%d").strftime("%Y-%m-%d")
                
                values = {'iq_name': kw['iq_name'], 'iq_result': kw['iq_result'], 
                        'iq_category': kw['iq_category'], 'iq_date': formatted_date}
                
                pi_users_list[0].sudo().write(values)
        
        return json.dumps({'result': True})
        
    @http.route('/set-latin-points', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def set_latin_points(self, **kw):
        
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', 'in', ['auth_platform'])])
        
        if len(admin_app_list) == 0:
            return json.dumps({'result': False})
        
        if 'adId' not in kw:
            _logger.info("adId not present")
            return json.dumps({'result': False})
            
        url_result = 'https://api.minepi.com/v2/ads_network/status/'+kw['adId']
        
        re = requests.get(url_result, headers={'Authorization': "Key " + admin_app_list[0].admin_key})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['identifier'] == kw['adId'] and result_dict['mediator_ack_status'] == "granted"):
                _logger.info("Not granted")
                _logger.info(str(result_dict))
                return json.dumps({'result': False})
        except:
            _logger.info("Ad authorization error")
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        pi_ad_new = False
        if len(pi_users_list) == 0:
            return json.dumps({'result': False})
        else:
            
            request.env.cr.execute("SELECT id FROM pi_users WHERE id = %s FOR UPDATE", [pi_users_list[0].id])
            
            pi_users_list[0].invalidate_cache(fnames=['points_latin'], ids=[pi_users_list[0].id])
            
            """
            if pi_users_list[0].pi_user_id != kw['pi_user_id']:
                _logger.info("not equeals pi_user_id")
                return json.dumps({'result': False})
            """
            
            now = datetime.now()  # Get current time (without date)
            current_date = now.date() # Obtenemos solo la fecha (sin hora), ej: 2023-11-23
            
            if pi_users_list[0].points_latin_daily:
                points_latin_daily = pi_users_list[0].points_latin_daily
            else:
                points_latin_daily = 0

            if not pi_users_list[0].pi_ad_datetime:
                points_latin_daily = 1
            elif pi_users_list[0].pi_ad_datetime.date() != current_date:
                points_latin_daily = 1
            else:
                points_latin_daily = points_latin_daily + 1
            
            values = {'points_latin': pi_users_list[0].points_latin + admin_app_list[0].points_latin_amount, 
                        'points_latin_daily': points_latin_daily}
            
            values.update({'x2_game': True})
            
            apps_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
            
            pi_ad_seconds = apps_list[0].pi_ad_seconds
            pi_ad_max = apps_list[0].pi_ad_max
            
            #if pi_users_list[0].unblocked:
            #    pi_ad_seconds = 28800
            #    pi_ad_max = 480
            
            if not pi_users_list[0].pi_ad_datetime:
                values.update({'pi_ad_datetime': datetime.now()})
                if pi_users_list[0].pi_ad_counter+1 >= pi_ad_max:
                    values.update({'pi_ad_counter': pi_users_list[0].pi_ad_counter+1})
                    pi_ad_new = False
                else:
                    values.update({'pi_ad_counter': pi_users_list[0].pi_ad_counter+1})
                    pi_ad_new = True
            elif pi_users_list[0].pi_ad_datetime >= (datetime.now() - timedelta(seconds=pi_ad_seconds)) and \
                pi_users_list[0].pi_ad_datetime <= datetime.now():
                if pi_users_list[0].pi_ad_counter+1 >= pi_ad_max:
                    values.update({'pi_ad_counter': pi_users_list[0].pi_ad_counter+1})
                    pi_ad_new = False
                else:
                    values.update({'pi_ad_counter': pi_users_list[0].pi_ad_counter+1})
                    pi_ad_new = True
            else:
                values.update({'pi_ad_datetime': datetime.now()})
                values.update({'pi_ad_counter': 1})
                
                if 1 >= pi_ad_max:
                    pi_ad_new = False
                else:
                    pi_ad_new = True
        
        pi_users_list[0].sudo().write(values)
        
        return json.dumps({'result': True, 'points_latin': admin_app_list[0].points_latin_amount, 'pi_ad_new': pi_ad_new, 'x2_game': pi_users_list[0].x2_game})
    
    @http.route('/set-latin-points-ai', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def set_latin_points_ai(self, **kw):
        
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', 'in', ['auth_platform'])])
        
        if len(admin_app_list) == 0:
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        pi_ad_new = False
        if len(pi_users_list) == 0:
            return json.dumps({'result': False})
        else:
            
            if not (pi_users_list[0].unblocked and admin_app_list[0].mainnet in ['Mainnet OFF', 'Mainnet ON']):
                return json.dumps({'result': False})
            
            request.env.cr.execute("SELECT id FROM pi_users WHERE id = %s FOR UPDATE", [pi_users_list[0].id])
            
            pi_users_list[0].invalidate_cache(fnames=['points_latin'], ids=[pi_users_list[0].id])
            
            values = {'points_latin': pi_users_list[0].points_latin + admin_app_list[0].points_latin_amount}
            
            values.update({'x2_game': True})
        
        pi_users_list[0].sudo().write(values)
        
        return json.dumps({'result': True, 'points_latin': admin_app_list[0].points_latin_amount, 'x2_game': pi_users_list[0].x2_game})
    
    @http.route('/pi-ad-automatic', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def pi_ad_automatic(self, **kw):
        
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', 'in', ['auth_platform'])])
        
        if len(admin_app_list) == 0:
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        if len(pi_users_list) == 0:
            return json.dumps({'result': False})
        else:
            """
            if pi_users_list[0].pi_user_id != kw['pi_user_id']:
                _logger.info("not equeals pi_user_id")
                return json.dumps({'result': False})
            """
            
            if not pi_users_list[0].unblocked:
                return json.dumps({'result': False})
            
            if 'pi_ad_automatic' not in kw:
                _logger.info("pi_ad_automatic not present")
                return json.dumps({'result': False})
            
            values = {'pi_ad_automatic': json.loads(kw['pi_ad_automatic'].lower())}
        
        pi_users_list[0].sudo().write(values)
        
        return json.dumps({'result': True, 'pi_ad_automatic': pi_users_list[0].pi_ad_automatic})
    
    @http.route('/avatar-user', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def avatar_user(self, **kw):
        
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', 'in', ['auth_platform'])])
        
        if len(admin_app_list) == 0:
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        if len(pi_users_list) == 0:
            return json.dumps({'result': False})
        else:
            """
            if pi_users_list[0].pi_user_id != kw['pi_user_id']:
                _logger.info("not equeals pi_user_id")
                return json.dumps({'result': False})
            """
            
            if not pi_users_list[0].unblocked:
                return json.dumps({'result': False})
            
            if 'avatar_user' not in kw:
                _logger.info("avatar_user not present")
                return json.dumps({'result': False})
            
            values = {'avatar_user': kw['avatar_user']}
        
        pi_users_list[0].sudo().write(values)
        
        return json.dumps({'result': True, 'avatar_user': pi_users_list[0].avatar_user, 'avatar_user_url': pi_users_list[0].avatar_user_url})
    
    @http.route('/validate-memo', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def validate_memo(self, **kw):
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        if len(pi_users_list) == 0:
            return json.dumps({'result': False})
        else:
            """
            if pi_users_list[0].pi_user_id != kw['pi_user_id']:
                _logger.info("not equeals pi_user_id")
                return json.dumps({'result': False})
            """
            
            if 'memo_id' not in kw:
                _logger.info("memo_id not present")
                return json.dumps({'result': False})
            #values = {'streaming_url': kw['streaming_url']}
            
            pi_transaction = request.env["pi.transactions"].sudo().search([('action', '=', 'complete'), ('action_type', '=', 'receive'), 
                                                        ('payment_id', '=', kw['memo_id']), ('pi_user_id', '=', pi_users_list[0].pi_user_id)])
            if len(pi_transaction) > 0:
                return json.dumps({'result': False})
                
            pi_transaction = request.env["pi.transactions"].sudo().search([('action', '!=', 'complete'), ('action_type', '=', 'receive'), 
                                                        ('payment_id', '=', kw['memo_id']), ('pi_user_id', '=', pi_users_list[0].pi_user_id)])
            
            if len(pi_transaction) > 0:
                pi_transaction.check_transactions_one_user()
                pi_transaction = request.env["pi.transactions"].sudo().search([('action', '=', 'complete'), ('action_type', '=', 'receive'), 
                                                        ('payment_id', '=', kw['memo_id']), ('pi_user_id', '=', pi_users_list[0].pi_user_id)])
                if len(pi_transaction) > 0:
                    return json.dumps({'result': True})
                return json.dumps({'result': False})
                
            admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_example')])
                
            url = 'https://api.minepi.com/v2/payments/' + kw['memo_id']
            
            re = requests.get(url,headers={'Authorization': "Key " + admin_app_list[0].admin_key})
            
            try:
                result = re.json()
                
                result_dict = json.loads(str(json.dumps(result)))
                
                if "direction" in result_dict and result_dict["direction"] == "user_to_app":
                    if "identifier" in result_dict and result_dict["identifier"] == kw['memo_id'] and \
                        "user_uid" in result_dict and result_dict["user_uid"] == pi_users_list[0].pi_user_id:
                            data_dict = {
                                'payment_id': kw['memo_id'],
                                'app_id': admin_app_list[0].id,
                                'pi_user_id': result_dict["user_uid"],
                                'action_type': 'receive'
                            }
                            request.env["pi.transactions"].sudo().create(data_dict)
                            request.env["pi.transactions"].sudo().search([('payment_id', '=', kw['memo_id'])]).check_transactions_one_user()
                            
                            pi_transaction = request.env["pi.transactions"].sudo().search([('action', '=', 'complete'), ('action_type', '=', 'receive'), 
                                                            ('payment_id', '=', kw['memo_id']), ('pi_user_id', '=', pi_users_list[0].pi_user_id)])
                            
                            if len(pi_transaction) > 0:
                                return json.dumps({'result': True})
                        
            except Exception as e:
                return json.dumps({"result": False, "error": "SERVER MESSAGE: " + str(re)})
        
        return json.dumps({'result': False})
        
    @http.route('/pi-api', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def pi_api(self, **kw):
        admin_apps_block_list = request.env["admin.apps"].sudo().search([('app', '=', "auth_platform"), ('block_points', '=', True)])
        
        if len(admin_apps_block_list) > 0:
            return json.dumps({'result': False})
        
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
                
            pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
            if len(pi_users_list) == 0:
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
            
            """
            if pi_users_list[0].pi_user_id != kw['pi_user_id']:
                _logger.info("not equeals pi_user_id")
                return json.dumps({'result': False})
            """
                
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        return request.env["admin.apps"].pi_api(kw)
        
    @http.route('/pi-points', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def pi_points(self, **kw):
        """
        admin_apps_block_list = request.env["admin.apps"].sudo().search([('app', '=', "auth_platform"), ('block_points', '=', True)])
        
        if len(admin_apps_block_list) > 0 and int(kw['points']) != 0:
            return json.dumps({'result': False})
        """
        
        if 'accessToken' not in kw:
            _logger.info("accessToken not present")
            return json.dumps({'result': False})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        #_logger.info(kw['accessToken'])
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'result': False})
        except:
            _logger.info("Authorization error")
            return json.dumps({'result': False})
        
        pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        
        points = 0            
        exchanged_latin = False
        previous_x2_game = False
        
        if len(pi_users_list) == 0:
            request.env["pi.users"].sudo().create({'name': kw['pi_user_code'],
                                                    'pi_user_id': kw['pi_user_id'],
                                                    'pi_user_code': kw['pi_user_code'],
                                                    'points': 0,
                                                    'points_chess': 0,
                                                    'points_sudoku': 0,
                                                    'points_snake': 0,
                                                    'points_latin': 0,
                                                    'x2_game': False,
                                                    'unblocked_datetime': False,
                                                    'user_agent': request.httprequest.environ.get('HTTP_USER_AGENT', ''),
                                                    'last_connection': datetime.now(),
                                                })
            pi_users_list = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw['pi_user_code'])])
        else:
            
            """
            if pi_users_list[0].pi_user_id != '':
                if pi_users_list[0].pi_user_id != kw['pi_user_id']:
                    _logger.info("not equeals pi_user_id")
                    return json.dumps({'result': False})
            """
            
            if 'points' not in kw:
                _logger.info("points not present")
                return json.dumps({'result': False})
            
            """
            if int(kw['points']) > 0:
                if 'passkey' not in kw:
                    _logger.info("PASSKEY NOT PRESENT")
                    return json.dumps({'result': False})
                    
                if kw['passkey'] != pi_users_list[0].passkey:
                    _logger.info("PASSKEY DOESN'T MATCH: " + str(kw['passkey']))
                    return json.dumps({'result': False})
            """
            
            values = {'name': kw['pi_user_code'],
                                'pi_user_id': kw['pi_user_id'],
                                'pi_user_code': kw['pi_user_code'],
                                'user_agent': request.httprequest.environ.get('HTTP_USER_AGENT', ''),
                                'last_connection': datetime.now(),
                            }
            
            points = float(kw['points'])
            
            exchanged_latin = False
            previous_x2_game = False
            
            if pi_users_list[0].unblocked:
                
                request.env.cr.execute("SELECT id FROM pi_users WHERE id = %s FOR UPDATE", [pi_users_list[0].id])
                
                pi_users_list[0].invalidate_cache(fnames=['points_latin'], ids=[pi_users_list[0].id])
                
                #if int(kw['points']) > 0:
                #    pi_users_winnners_count = request.env["pi.users"].sudo().search_count(winner_domain)
                #    
                #    if pi_users_winnners_count >= 10:
                #        return json.dumps({'result': False})
                
                #if pi_users_list[0].pi_user_id != '':
                if 'app_client' in kw:
                    
                    if pi_users_list[0].x2_game:
                        points = points*2
                    
                    if kw['app_client'] == "auth_platform":
                        if points > 0 and points <= 40:
                            values.update({'points_latin': pi_users_list[0].points_latin + points})
                            values.update({'points_chess': pi_users_list[0].points_chess + points})
                            values.update({'points_chess_wins': pi_users_list[0].points_chess_wins + 1 })
                            if points > pi_users_list[0].points_chess_last:
                                values.update({'points_chess_last': points})
                            values.update({'x2_game': False})
                            
                            if 'action' in kw:
                                if kw['action'] == "exchange":
                                    if 'latin_points' in kw:
                                        if pi_users_list[0].points_latin - float(kw['latin_points']) < 0:
                                            return json.dumps({'result': True, 
                                                'exchanged_latin': False, 
                                                'reason': 'not_enough_latin_points'})
                                        else:
                                            values.update({'points_latin': pi_users_list[0].points_latin - float(kw['latin_points'])})
                                            exchanged_latin = True
                    elif kw['app_client'] == "auth_pidoku":
                        if points > 0 and points <= 24:
                            values.update({'points_latin': pi_users_list[0].points_latin + points})
                            values.update({'points_sudoku': pi_users_list[0].points_sudoku + points})
                            values.update({'points_sudoku_wins': pi_users_list[0].points_sudoku_wins + 1 })
                            if points > pi_users_list[0].points_sudoku_last:
                                values.update({'points_sudoku_last': points})
                            values.update({'x2_game': False})
                            
                            if 'action' in kw:
                                if kw['action'] == "exchange":
                                    if 'latin_points' in kw:
                                        if pi_users_list[0].points_latin - float(kw['latin_points']) < 0:
                                            return json.dumps({'result': True, 
                                                'exchanged_latin': False, 
                                                'reason': 'not_enough_latin_points'})
                                        else:
                                            values.update({'points_latin': pi_users_list[0].points_latin - float(kw['latin_points'])})
                                            exchanged_latin = True
                    elif kw['app_client'] == "auth_snake":
                        if points > 0:
                            values.update({'points_latin': pi_users_list[0].points_latin + points})
                            values.update({'points_snake': pi_users_list[0].points_snake + points})
                            values.update({'points_snake_wins': pi_users_list[0].points_snake_wins + 1 })
                            if points > pi_users_list[0].points_snake_last:
                                values.update({'points_snake_last': points})
                            if points == 4 and pi_users_list[0].x2_game:
                                values.update({'x2_game': False})
                            
                            if 'action' in kw:
                                if kw['action'] == "exchange":
                                    if 'latin_points' in kw:
                                        if pi_users_list[0].points_latin - float(kw['latin_points']) < 0:
                                            return json.dumps({'result': True, 
                                                'exchanged_latin': False, 
                                                'reason': 'not_enough_latin_points'})
                                        else:
                                            values.update({'points_latin': pi_users_list[0].points_latin - float(kw['latin_points']), 'x2_game': False})
                                            exchanged_latin = True
            elif not pi_users_list[0].unblocked and int(points) > 0:
                return json.dumps({'result': False})
            
            previous_x2_game = pi_users_list[0].x2_game
            
            pi_users_list[0].sudo().write(values)
        
        request.env.cr.commit()
        
        return json.dumps({'result': True, 'x2_game': pi_users_list[0].x2_game, 'previous_x2_game': previous_x2_game, 'points': points, 'exchanged_latin': exchanged_latin})
    
    @http.route('/get-general-ranking/<string:pi_user_code>', type='http', auth="public", website=True, csrf=False)
    def get_general_ranking_user(self, pi_user_code, **kw):
        domains_def = self.leaders_domain_def()
        leaders_domain = domains_def['leaders_domain']
        winner_domain = domains_def['winner_domain']
        winner_chess_domain = domains_def['winner_chess_domain']
        winner_sudoku_domain = domains_def['winner_sudoku_domain']
        winner_snake_domain = domains_def['winner_snake_domain']

        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            general_ranking = []
            total_users_count = 0
            total_users_verified_count = 0
        else:
            general_ranking = admin_app_list[0].pi_users_general_ranking_ids
            total_users_count = admin_app_list[0].total_users_count
            total_users_verified_count = admin_app_list[0].total_users_verified_count
        
        pi_users_verified_count = int(total_users_verified_count)
        
        pi_users_count = int(total_users_count)
        
        pi_users_list = general_ranking
        
        pi_user = request.env["pi.users"].sudo().search([('pi_user_code', '=', pi_user_code)])
        
        return http.request.render('website_pinetwork_odoo.general_ranking', {'pi_users_verified_count': pi_users_verified_count, 'pi_users_count': pi_users_count, 'pi_users_list': pi_users_list, 'pi_user': pi_user})
        
    @http.route('/get-general-ranking/', type='http', auth="public", website=True, csrf=False)
    def get_general_ranking(self, **kw):
        domains_def = self.leaders_domain_def()
        leaders_domain = domains_def['leaders_domain']
        winner_domain = domains_def['winner_domain']
        winner_chess_domain = domains_def['winner_chess_domain']
        winner_sudoku_domain = domains_def['winner_sudoku_domain']
        winner_snake_domain = domains_def['winner_snake_domain']
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            general_ranking = []
            total_users_count = 0
            total_users_verified_count = 0
        else:
            general_ranking = admin_app_list[0].pi_users_general_ranking_ids
            total_users_count = admin_app_list[0].total_users_count
            total_users_verified_count = admin_app_list[0].total_users_verified_count
        
        pi_users_verified_count = int(total_users_verified_count)
        
        pi_users_count = int(total_users_count)
        
        pi_users_list = general_ranking
        
        return http.request.render('website_pinetwork_odoo.general_ranking', {'pi_users_verified_count': pi_users_verified_count, 'pi_users_count': pi_users_count, 'pi_users_list': pi_users_list})
        
    @http.route('/get-points/<string:pi_user_code>', type='http', auth="public", website=True, csrf=False)
    def get_points_user(self, pi_user_code, **kw):
        domains_def = self.leaders_domain_def()
        leaders_domain = domains_def['leaders_domain']
        winner_domain = domains_def['winner_domain']
        winner_chess_domain = domains_def['winner_chess_domain']
        winner_sudoku_domain = domains_def['winner_sudoku_domain']
        winner_snake_domain = domains_def['winner_snake_domain']

        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            total_users_count = 0
            total_users_verified_count = 0
            pi_users_leaders_ids = []
        else:
            total_users_count = admin_app_list[0].total_users_count
            total_users_verified_count = admin_app_list[0].total_users_verified_count
            pi_users_leaders_ids = admin_app_list[0].pi_users_leaders_ids
        
        pi_users_verified_count = int(total_users_verified_count)
        
        pi_users_count = int(total_users_count)
        
        pi_users_list = pi_users_leaders_ids
        
        pi_user = request.env["pi.users"].sudo().search([('pi_user_code', '=', pi_user_code)])
        
        return http.request.render('website_pinetwork_odoo.list_points', {'pi_users_verified_count': pi_users_verified_count, 'pi_users_count': pi_users_count, 'pi_users_list': pi_users_list, 'pi_user': pi_user})
        
    @http.route('/get-points/', type='http', auth="public", website=True, csrf=False)
    def get_points(self, **kw):
        domains_def = self.leaders_domain_def()
        leaders_domain = domains_def['leaders_domain']
        winner_domain = domains_def['winner_domain']
        winner_chess_domain = domains_def['winner_chess_domain']
        winner_sudoku_domain = domains_def['winner_sudoku_domain']
        winner_snake_domain = domains_def['winner_snake_domain']
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            total_users_count = 0
            total_users_verified_count = 0
            pi_users_leaders_ids = []
        else:
            total_users_count = admin_app_list[0].total_users_count
            total_users_verified_count = admin_app_list[0].total_users_verified_count
            pi_users_leaders_ids = admin_app_list[0].pi_users_leaders_ids
        
        pi_users_verified_count = int(total_users_verified_count)
        
        pi_users_count = int(total_users_count)
        
        pi_users_list = pi_users_leaders_ids
        
        return http.request.render('website_pinetwork_odoo.list_points', {'pi_users_verified_count': pi_users_verified_count, 'pi_users_count': pi_users_count, 'pi_users_list': pi_users_list})
    
    """
    @http.route('/get-top10-zone/<string:pi_user_code>', type='http', auth="public", website=True)
    def get_top10_zone_user(self, pi_user_code, **kw):
        pi_users_verified_count = request.env["pi.users"].sudo().search_count(leaders_domain)
        
        pi_users_count = request.env["pi.users"].sudo().search_count([])
        
        pi_users_list = request.env["pi.users"].sudo().search(winner_domain, limit=10, order="points desc,unblocked desc,points_datetime asc")
        
        pi_user = request.env["pi.users"].sudo().search([('pi_user_code', '=', pi_user_code)])
        
        return http.request.render('website_pinetwork_odoo.list_winners', {'pi_users_verified_count': pi_users_verified_count, 'pi_users_count': pi_users_count, 'pi_users_list': pi_users_list, 'pi_user': pi_user})
    """
        
    @http.route('/get-top10-zone/', type='http', auth="public", website=True, csrf=False)
    def get_top10_zone(self, **kw):
        domains_def = self.leaders_domain_def()
        leaders_domain = domains_def['leaders_domain']
        winner_domain = domains_def['winner_domain']
        winner_chess_domain = domains_def['winner_chess_domain']
        winner_sudoku_domain = domains_def['winner_sudoku_domain']
        winner_snake_domain = domains_def['winner_snake_domain']
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            total_users_count = 0
            total_users_verified_count = 0
            pi_users_top10_ids = []
            pi_users_top10_chess_ids = []
            pi_users_top10_snake_ids = []
            pi_users_top10_sudoku_ids = []
        else:
            total_users_count = admin_app_list[0].total_users_count
            total_users_verified_count = admin_app_list[0].total_users_verified_count
            pi_users_top10_ids = admin_app_list[0].pi_users_top10_ids
            pi_users_top10_chess_ids = admin_app_list[0].pi_users_top10_chess_ids
            pi_users_top10_snake_ids = admin_app_list[0].pi_users_top10_snake_ids
            pi_users_top10_sudoku_ids = admin_app_list[0].pi_users_top10_sudoku_ids
        
        pi_users_verified_count = int(total_users_verified_count)
        
        pi_users_count = int(total_users_count)
        
        pi_users_list = pi_users_top10_ids
        
        pi_users_list_chess = pi_users_top10_chess_ids
        pi_users_list_snake = pi_users_top10_snake_ids
        pi_users_list_sudoku = pi_users_top10_sudoku_ids

        return http.request.render('website_pinetwork_odoo.list_winners', {'pi_users_verified_count': pi_users_verified_count, 'pi_users_count': pi_users_count, 'pi_users_list': pi_users_list, 'pi_users_list_chess': pi_users_list_chess, 'pi_users_list_snake': pi_users_list_snake, 'pi_users_list_sudoku': pi_users_list_sudoku})
    
    @http.route('/get-top10-zone/<string:pi_user_code>', type='http', auth="public", website=True, csrf=False)
    def get_top10_zone_user(self, pi_user_code, **kw):
        domains_def = self.leaders_domain_def()
        leaders_domain = domains_def['leaders_domain']
        winner_domain = domains_def['winner_domain']
        winner_chess_domain = domains_def['winner_chess_domain']
        winner_sudoku_domain = domains_def['winner_sudoku_domain']
        winner_snake_domain = domains_def['winner_snake_domain']
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            total_users_count = 0
            total_users_verified_count = 0
            pi_users_top10_ids = []
            pi_users_top10_chess_ids = []
            pi_users_top10_snake_ids = []
            pi_users_top10_sudoku_ids = []
        else:
            total_users_count = admin_app_list[0].total_users_count
            total_users_verified_count = admin_app_list[0].total_users_verified_count
            pi_users_top10_ids = admin_app_list[0].pi_users_top10_ids
            pi_users_top10_chess_ids = admin_app_list[0].pi_users_top10_chess_ids
            pi_users_top10_snake_ids = admin_app_list[0].pi_users_top10_snake_ids
            pi_users_top10_sudoku_ids = admin_app_list[0].pi_users_top10_sudoku_ids
        
        pi_users_verified_count = int(total_users_verified_count)
        
        pi_users_count = int(total_users_count)
        
        pi_users_list = pi_users_top10_ids
        
        pi_users_list_chess = pi_users_top10_chess_ids
        pi_users_list_snake = pi_users_top10_snake_ids
        pi_users_list_sudoku = pi_users_top10_sudoku_ids
        
        pi_user = request.env["pi.users"].sudo().search([('pi_user_code', '=', pi_user_code)])
        
        return http.request.render('website_pinetwork_odoo.list_winners', {'pi_users_verified_count': pi_users_verified_count, 'pi_users_count': pi_users_count, 'pi_users_list': pi_users_list, 'pi_user': pi_user, 'pi_users_list_chess': pi_users_list_chess, 'pi_users_list_snake': pi_users_list_snake, 'pi_users_list_sudoku': pi_users_list_sudoku})
        
    @http.route('/get-winners-zone/', type='http', auth="public", website=True, csrf=False)
    def get_winners_zone(self, **kw):
        domains_def = self.leaders_domain_def()
        leaders_domain = domains_def['leaders_domain']
        winner_domain = domains_def['winner_domain']
        winner_chess_domain = domains_def['winner_chess_domain']
        winner_sudoku_domain = domains_def['winner_sudoku_domain']
        winner_snake_domain = domains_def['winner_snake_domain']
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            user_winners = []
            pi_users_winners_count = 0
            pi_users_winners_datetime = ""
            pi_users_winners_to_pay = 0
            total_users_count = 0
            total_users_verified_count = 0
        else:
            user_winners = admin_app_list[0].pi_users_winners_ids
            pi_users_winners_count = admin_app_list[0].pi_users_winners_count
            pi_users_winners_datetime = admin_app_list[0].pi_users_winners_datetime
            pi_users_winners_to_pay = admin_app_list[0].pi_users_winners_to_pay
            total_users_count = admin_app_list[0].total_users_count
            total_users_verified_count = admin_app_list[0].total_users_verified_count
        
        pi_users_verified_count = int(total_users_verified_count)
        
        pi_users_count = int(total_users_count)
        
        pi_users_list = user_winners
        
        return http.request.render('website_pinetwork_odoo.list_winners_zone', {'pi_users_winners_count': pi_users_winners_count, 'pi_users_winners_to_pay': pi_users_winners_to_pay, 'pi_users_verified_count': pi_users_verified_count, 'pi_users_count': pi_users_count, 'pi_users_list': pi_users_list, 'pi_users_winners_datetime': pi_users_winners_datetime})

    @http.route('/get-winners-zone/<string:pi_user_code>', type='http', auth="public", website=True, csrf=False)
    def get_winners_zone_user(self, pi_user_code, **kw):
        domains_def = self.leaders_domain_def()
        leaders_domain = domains_def['leaders_domain']
        winner_domain = domains_def['winner_domain']
        winner_chess_domain = domains_def['winner_chess_domain']
        winner_sudoku_domain = domains_def['winner_sudoku_domain']
        winner_snake_domain = domains_def['winner_snake_domain']
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            user_winners = []
            pi_users_winners_count = 0
            pi_users_winners_datetime = ""
            pi_users_winners_to_pay = 0
            total_users_count = 0
            total_users_verified_count = 0
        else:
            user_winners = admin_app_list[0].pi_users_winners_ids
            pi_users_winners_count = admin_app_list[0].pi_users_winners_count
            pi_users_winners_datetime = admin_app_list[0].pi_users_winners_datetime
            pi_users_winners_to_pay = admin_app_list[0].pi_users_winners_to_pay
            total_users_count = admin_app_list[0].total_users_count
            total_users_verified_count = admin_app_list[0].total_users_verified_count
        
        pi_users_verified_count = int(total_users_verified_count)
        
        pi_users_count = int(total_users_count)
        
        pi_users_list = user_winners
        
        pi_user = request.env["pi.users"].sudo().search([('pi_user_code', '=', pi_user_code)])
        
        return http.request.render('website_pinetwork_odoo.list_winners_zone', {'pi_users_winners_count': pi_users_winners_count, 'pi_users_winners_to_pay': pi_users_winners_to_pay, 'pi_users_verified_count': pi_users_verified_count, 'pi_users_count': pi_users_count, 'pi_users_list': pi_users_list, 'pi_users_winners_datetime': pi_users_winners_datetime, 'pi_user': pi_user})
    
    @http.route('/get-streamers-zone/', type='http', auth="public", website=True, csrf=False)
    def get_streamers_zone(self, **kw):
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            total_users_count = 0
            total_users_verified_count = 0
            top_50_streamers = []
        else:
            total_users_count = admin_app_list[0].total_users_count
            total_users_verified_count = admin_app_list[0].total_users_verified_count
            top_50_streamers = admin_app_list[0].top_50_streamers_ids
        
        pi_users_list = top_50_streamers
        
        pi_users_verified_count = int(total_users_verified_count)
        
        pi_users_count = int(total_users_count)
        
        return http.request.render('website_pinetwork_odoo.list_streamer_zone', {'pi_users_verified_count': pi_users_verified_count, 'pi_users_count': pi_users_count, 'pi_users_list': pi_users_list})

    @http.route('/get-streamers-zone/<string:pi_user_code>', type='http', auth="public", website=True, csrf=False)
    def get_streamers_zone_user(self, pi_user_code, **kw):
        
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            total_users_count = 0
            total_users_verified_count = 0
            top_50_streamers = []
        else:
            total_users_count = admin_app_list[0].total_users_count
            total_users_verified_count = admin_app_list[0].total_users_verified_count
            top_50_streamers = admin_app_list[0].top_50_streamers_ids
        
        pi_users_list = top_50_streamers
        
        pi_users_verified_count = int(total_users_verified_count)
        
        pi_users_count = int(total_users_count)
        
        pi_user = request.env["pi.users"].sudo().search([('pi_user_code', '=', pi_user_code)])
        
        return http.request.render('website_pinetwork_odoo.list_streamer_zone', {'pi_users_verified_count': pi_users_verified_count, 'pi_users_count': pi_users_count, 'pi_users_list': pi_users_list, 'pi_user': pi_user})
        
    @http.route('/get-credits/', type='http', auth="public", website=True, csrf=False)
    def get_credits(self, **kw):
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            mainnet = ""
        else:
            mainnet = admin_app_list[0].mainnet
            
        if mainnet in ['Mainnet OFF', 'Mainnet ON']:
            return False
        
        return http.request.render('website_pinetwork_odoo.list_credits')

    @http.route('/get-credits-data/', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def get_credits_data(self, **kw):
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            mainnet = ""
        else:
            mainnet = admin_app_list[0].mainnet
            
        if mainnet in ['Mainnet OFF', 'Mainnet ON']:
            return False
        
        #_logger.info(str(kw))
        
        draw = kw['draw'];
        row = kw['start'];
        rowperpage = kw['length'];
        #columnIndex = kw["order[0][column]"]
        columnName = kw["columns[0][data]"]
        #columnSortOrder = kw["order[0][dir]"]
        searchValue = kw["search[value]"]
        
        #if searchValue.lower() == "is verified":
        #    domain_filter = [('donator', '=', True), ('unblocked_datetime', '>=', datetime.now() - timedelta(days=30))]
        #elif searchValue.lower() == "not verified":
        #    domain_filter = [('donator', '=', True), ('unblocked_datetime', '<', datetime.now() - timedelta(days=30))]
        #else:
        
        domain_filter = [('donator', '=', True), ('unblocked_datetime', '>=', datetime.now() - timedelta(days=30)), '|', ('pi_user_code', 'ilike', '%' + searchValue + '%'), ('paid_in_all_donations', 'ilike', '%' + searchValue + '%')]
        
        pi_users_count = request.env["pi.users"].sudo().search_count([('donator', '=', True), ('unblocked_datetime', '>=', datetime.now() - timedelta(days=30))])
        
        pi_users_count_filter = request.env["pi.users"].sudo().search_count(domain_filter)
        
        pi_users_list = request.env["pi.users"].sudo().search(domain_filter, order="paid_in_all_donations desc, unblocked_datetime desc", limit=int(rowperpage), offset=int(row))
        
        data = []
        for i in pi_users_list:
            verified = ""
            if i.unblocked:
                if request.env.context.get("lang") == "es_ES":
                    verified = " (<i class='fa fa-check-circle-o'></i>, " + str(i.unblocked_datetime) + " UTC)"
                else:
                    verified = " (<i class='fa fa-check-circle-o'></i>, " + str(i.unblocked_datetime) + " UTC)"
            else:
                verified = ""
            
            if request.env.context.get("lang") == "es_ES":
                data.append({'pi_user_code': "<strong translate='no'>" + i.pi_user_code + "</strong>" + verified + ". Donación: " + str('{:,}'.format(i.paid_in_all_donations)) + " Pi"})
            else:
                data.append({'pi_user_code': "<strong translate='no'>" + i.pi_user_code + "</strong>" + verified + ". Donation: " + str('{:,}'.format(i.paid_in_all_donations)) + " Pi"})
        
        return json.dumps({'draw': int(draw), 'aaData': data, "iTotalRecords": pi_users_count, "iTotalDisplayRecords": pi_users_count_filter})
    
    @http.route('/latinchain-academy/', type='http', auth="public", website=True, csrf=False)
    def latinchain_academy(self, **kw):
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            sandbox = False
            mainnet = ""
            google_adsense = ""
        else:
            sandbox = admin_app_list[0].sandbox
            mainnet = admin_app_list[0].mainnet
            google_adsense = admin_app_list[0].google_adsense
        
        return http.request.render('website_pinetwork_odoo.latinchain_academy', {'no_footer': False, 'sandbox': sandbox, 'mainnet': mainnet, 'google_adsense': google_adsense})
    
    @http.route('/latinchain-sports/', type='http', auth="public", website=True, csrf=False)
    def latinchain_sports(self, **kw):
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            sandbox = False
            mainnet = ""
            google_adsense = ""
        else:
            sandbox = admin_app_list[0].sandbox
            mainnet = admin_app_list[0].mainnet
            google_adsense = admin_app_list[0].google_adsense
        
        return http.request.render('website_pinetwork_odoo.latinchain_sports', {'no_footer': False, 'sandbox': sandbox, 'mainnet': mainnet, 'google_adsense': google_adsense})
    
    @http.route('/get-transactions/', type='http', auth="public", website=True, csrf=False)
    def get_transactions(self, **kw):
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            sandbox = False
            mainnet = ""
            google_adsense = ""
        else:
            sandbox = admin_app_list[0].sandbox
            mainnet = admin_app_list[0].mainnet
            google_adsense = admin_app_list[0].google_adsense
        
        return http.request.render('website_pinetwork_odoo.list_transactions', {'company_latinchain_id': request.env['res.company']._company_default_get(), 'no_footer': False, 'sandbox': sandbox, 'mainnet': mainnet, 'google_adsense': google_adsense})

    @http.route('/get-transactions-data/<string:source>', type='http', auth="public", website=True, methods=['POST'], csrf=False)
    def get_transactions_data(self, source, **kw):
        #_logger.info(str(kw))
        
        draw = kw['draw']
        row = kw['start']
        rowperpage = kw['length']
        #columnIndex = kw["order[0][column]"]
        columnName = kw["columns[0][data]"]
        #columnSortOrder = kw["order[0][dir]"]
        searchValue = kw["search[value]"]
        
        if 'accessToken' not in kw or kw['accessToken'] == "":
            return json.dumps({'draw': int(draw), 'aaData': [], "iTotalRecords": 0, "iTotalDisplayRecords": 0})
        
        re = requests.get('https://api.minepi.com/v2/me',headers={'Authorization': "Bearer " + kw['accessToken']})
        #_logger.info(kw['accessToken'])
        try:
            result = re.json()
            
            result_dict = json.loads(str(json.dumps(result)))
            
            if not (result_dict['uid'] == kw['pi_user_id'] and result_dict['username'] == kw['pi_user_code']):
                _logger.info("Authorization failed")
                return json.dumps({'draw': int(draw), 'aaData': [], "iTotalRecords": 0, "iTotalDisplayRecords": 0})
        except:
            _logger.info("Authorization error")
            return json.dumps({'draw': int(draw), 'aaData': [], "iTotalRecords": 0, "iTotalDisplayRecords": 0})
        
        pi_user = request.env["pi.users"].sudo().search([('pi_user_code', '=', kw["pi_user_code"])])
        
        if len(pi_user) == 0:
            return json.dumps({'draw': int(draw), 'aaData': [], "iTotalRecords": 0, "iTotalDisplayRecords": 0})
        
        pi_transactions_count = request.env["pi.transactions"].sudo().search_count([('id', 'in', pi_user[0].pi_transactions_ids.ids), ('action', '=', 'complete')])
        
        pi_transactions_count_filter = request.env["pi.transactions"].sudo().search_count([('id', 'in', pi_user[0].pi_transactions_ids.ids), ('action', '=', 'complete'), '|', ('amount', 'ilike', '%' + searchValue + '%'), '|', ('memo', 'ilike', '%' + searchValue + '%'), '|', ('create_date', 'ilike', '%' + searchValue + '%'), ('txid', 'ilike', '%' + searchValue + '%')])
        
        pi_transactions_list = request.env["pi.transactions"].sudo().search([('id', 'in', pi_user[0].pi_transactions_ids.ids), ('action', '=', 'complete'), '|', ('amount', 'ilike', '%' + searchValue + '%'), '|', ('memo', 'ilike', '%' + searchValue + '%'), '|', ('create_date', 'ilike', '%' + searchValue + '%'), ('txid', 'ilike', '%' + searchValue + '%')], order="create_date desc", limit=int(rowperpage), offset=int(row))
        
        data = []
        for i in pi_transactions_list:
            direction = ""
            if i.token_type == "pinetwork":
                token_type = "Pi"
            elif i.token_type == "latinchain":
                token_type = "LatinChain"
            else:
                token_type = "Pi"
            if i.action_type == "receive":
                direction = " <span style='color:red'><i class='fa fa-arrow-up'></i></span>"
            elif i.action_type == "send":
                direction = " <span style='color:green'><i class='fa fa-arrow-down'></i></span>"
            if source == "radioforus":
                data.append({'memo': i.memo + direction + " (" + str(i.create_date) + " UTC)", 'amount': str('{:,}'.format(i.amount)) + " " + token_type, 'txid': " <button class='btn btn-link' onclick='$.colorbox({fixed: true, href:\"" + i.txid_url + "\", iframe:true, width: \"100%\", height: \"90%\", maxWidth: \"100%\", maxHeight: \"90%\", top: \"0%\", bottom: \"10%\", onOpen: function(){$(\"body\").css(\"overflow\", \"hidden\");}, onClosed: function(){$(\"body\").css(\"overflow\", \"auto\");}});'>" + i.txid[:4] + "..." + i.txid[-4:] + "</button><button class='btn btn-primary' onclick='copyToClipboard(\"" + i.txid_url + "\");'>Copy</button>"})
            else:
                data.append({'memo': i.memo + direction + " (" + str(i.create_date) + " UTC)", 'amount': str('{:,}'.format(i.amount)) + " " + token_type, 'txid': " <button class='btn btn-link' onclick='$.colorbox({fixed: true, href:\"" + i.txid_url + "\", iframe:true, width: \"100%\", height: \"100%\", maxWidth: \"100%\", maxHeight: \"100%\"});'>" + i.txid[:4] + "..." + i.txid[-4:] + "</button><button class='btn btn-primary' onclick='copyToClipboard(\"" + i.txid_url + "\");'>Copy</button>"})
        
        return json.dumps({'draw': int(draw), 'aaData': data, "iTotalRecords": pi_transactions_count, "iTotalDisplayRecords": pi_transactions_count_filter})
        
    @http.route('/validation-key.txt', type='http', auth="public", website=True, csrf=False)
    def validation_txt(self, **kw):
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            validation_key = ""
        else:
            validation_key = admin_app_list[0].validation_key

        #"9ab0680599b4a0d44a5c46a500ef78ba0753c8772401d6df13e5a1158f293cd603c4a257723d964e300759deb38470fa1bd000018823d156bfc618f88bba81b5"
        return validation_key
        
    @http.route('/piapp-link-verification.txt', type='http', auth="public", website=True, csrf=False)
    def piapp_link_verification(self, **kw):
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            validation_key = ""
        else:
            if admin_app_list[0].mainnet in ["Mainnet ON", "Mainnet OFF"]:
                validation_key = "HIxYDFeM8j4zC4A7BT_oZWNJLKUS9HI9"
            else:
                validation_key = "hh4KuEUkRhMTGItK2peuIYI4wlp1yHbN"

        return validation_key
        
    @http.route('/ads.txt', type='http', auth="public", website=True, csrf=False)
    def google_adsense_txt(self, **kw):
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            google_adsense_ads_txt = ""
        else:
            google_adsense_ads_txt = admin_app_list[0].google_adsense_ads_txt
            
            if admin_app_list[0].mainnet in ["Testnet ON", "Testnet OFF"]:
                return Response(template='website.page_404', status=404)

        headers = {'Content-Type': 'text; charset=UTF-8'}
        return Response(google_adsense_ads_txt, headers=headers)

    @http.route('/c31e6c84fe776276bd8ee62aa064f70c.txt', type='http', auth="public", website=True, csrf=False)
    def coinzilla_txt(self, **kw):

        return "c31e6c84fe776276bd8ee62aa064f70c"
    
    """
    @http.route('/gemini-native-image.png', type='http', auth='public')
    def gemini_image(self, **kwargs):
        file_folder = os.path.dirname(os.path.realpath(__file__))
        
        img_array = [file_folder + "/" + "../static/src/ai-images/Gemini_Generated_Image_Buenos_Aires.png",
                    file_folder + "/" + "../static/src/ai-images/Gemini_Generated_Image_Caracas.png",
                    file_folder + "/" + "../static/src/ai-images/Gemini_Generated_Image_Los_Angeles.png",
                    file_folder + "/" + "../static/src/ai-images/Gemini_Generated_Image_Mexico_City.png",
                    file_folder + "/" + "../static/src/ai-images/Gemini_Generated_Image_Seoul.png",
                    file_folder + "/" + "../static/src/ai-images/Gemini_Generated_Image_Shanghai.png",
                    file_folder + "/" + "../static/src/ai-images/Gemini_Generated_Image_Tokyo.png",
                    file_folder + "/" + "../static/src/ai-images/Gemini_Generated_Image_Vietnam.png",
                    file_folder + "/" + "../static/src/ai-images/Gemini_Generated_Image_Honduras.png"]
        
        random_integer = random.randint(0, 8)
        
        #try:
        with open(img_array[random_integer], 'rb') as f:
            image_data = f.read()
        return request.make_response(
            image_data,
            headers=[('Content-Type', 'image/png')]  # Adjust content type if needed
        )
        #except FileNotFoundError:
        #    return request.not_found()
    """

    @http.route('/.well-known/pi.toml', type='http', auth="public", website=True, csrf=False)
    def pi_toml(self, **kw):
        admin_app_list = request.env["admin.apps"].sudo().search([('app', '=', 'auth_platform')])
        
        if len(admin_app_list) == 0:
            pi_toml = ""
        else:
            if admin_app_list[0].mainnet in ["Mainnet ON"]:
                #FOR MAINNET
                pi_toml = """
                    NETWORK_PASSPHRASE = "Pi Mainnet"
                    VERSION = "2.1.0"

                    [DOCUMENTATION]
                    ORG_NAME = "LatinChain Platform"
                    ORG_URL = "https://latin-chain.com"
                    ORG_LOGO = "https://latin-chain.com/website_pinetwork_odoo/static/src/img/latin-chain-logo.png"
                    ORG_DESCRIPTION = "Latin gaming app on the Pi Network"

                    # Official Accounts
                    ACCOUNTS = [
                      "",  # Issuer
                      ""   # Distribution
                    ]

                    [[CURRENCIES]]
                    code="LatinChain"
                    issuer="GAORGY7GWJYSARCO7KZH3QRX2FQKD25KQSTQJPKWE7WZTEBBHTSUDAA5"
                    name="LatinChain Token"
                    desc="Token for LatinChain Platform on Mainnet."
                    image="https://latin-chain.com/website_pinetwork_odoo/static/src/img/latin-chain-logo.png"
                    status = "live"            # change to "live" after Mainnet launch
                    display_decimals = 7
                    conditions = "Not yet available for Pi Mainnet." 
                """

            else:
                #FOR TESTNET
                pi_toml = """
                    NETWORK_PASSPHRASE = "Pi Testnet"
                    VERSION = "2.1.0"

                    [DOCUMENTATION]
                    ORG_NAME = "LatinChain Platform"
                    ORG_URL = "https://latin-chain.com"
                    ORG_LOGO = "https://latin-chain.com/website_pinetwork_odoo/static/src/img/latin-chain-logo.png"
                    ORG_DESCRIPTION = "Latin gaming app on Pi Network"

                    # Official Accounts
                    ACCOUNTS = [
                      "GAORGY7GWJYSARCO7KZH3QRX2FQKD25KQSTQJPKWE7WZTEBBHTSUDAA5",  # Issuer
                      "GATM5ZWJTTMZBDCGDZJNYMTC2IUMTXC7I2VXIBXHVOCALUYWC5U4LXXO"   # Distribution
                    ]

                    [[CURRENCIES]]
                    code="LatinChain"
                    issuer="GAORGY7GWJYSARCO7KZH3QRX2FQKD25KQSTQJPKWE7WZTEBBHTSUDAA5"
                    name="LatinChain Token"
                    desc="Token for LatinChain Platform on Testnet and has no value."
                    image="https://test.latin-chain.com/website_pinetwork_odoo/static/src/img/latin-chain-logo.png"
                    status = "test"            # change to "live" after Mainnet launch
                    display_decimals = 7
                    conditions = "Available for Pi Testnet educational and utility purposes." 
                """

        pi_toml = textwrap.dedent(pi_toml).strip()

        headers = {'Content-Type': 'text; charset=UTF-8'}
        return Response(pi_toml, headers=headers)

    @http.route('/fetch-rss-as-json', type='http', auth="public", website=True, csrf=False)
    def fetch_rss_as_json(self, **kw):
        # 1. Uso de .get() para evitar errores "KeyError" si falta un parámetro
        rss_url = kw.get('rss_url')
        order_by = kw.get('order_by', 'pubDate')
        order_dir = kw.get('order_dir', 'desc')
        
        if not rss_url:
             return http.request.make_response(
                 json.dumps({"status": "error", "message": "No RSS URL provided."}),
                 headers=[('Content-Type', 'application/json')]
             )

        """
        Fetches an RSS feed using a custom User-Agent, parses it, 
        and returns it as a JSON string, sorted by the specified parameters.
        """
        
        try:
            # 2. Descargar el XML simulando ser un navegador (Bypass básico de Cloudflare/WAF)
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'application/rss+xml, application/xml, application/atom+xml, text/xml, text/html, */*'
            }
            # Un timeout previene que tu servidor de Odoo se quede colgado si el feed no responde
            response = requests.get(rss_url, headers=headers, timeout=10)
            response.raise_for_status() # Lanza excepción si hay un error HTTP 4xx o 5xx

            # 3. Parsear el contenido descargado en lugar de la URL
            parsed_feed = feedparser.parse(response.content)

        except requests.exceptions.RequestException as e:
            return http.request.make_response(
                json.dumps({"status": "error", "message": f"HTTP Error fetching RSS feed: {str(e)}"}),
                headers=[('Content-Type', 'application/json')]
            )

        #limited_entries = parsed_feed.entries[:10]
        limited_entries = parsed_feed.entries
        
        # Check if the feed was fetched successfully
        if parsed_feed.bozo and not limited_entries:
            return http.request.make_response(
                json.dumps({"status": "error", "message": "Failed to parse RSS feed or feed is empty."}),
                headers=[('Content-Type', 'application/json')]
            )

        # 4. Extract Feed Metadata
        feed_info = {
            "url": rss_url,
            "title": parsed_feed.feed.get("title", ""),
            "link": parsed_feed.feed.get("link", ""),
            "author": parsed_feed.feed.get("author", ""),
            "description": parsed_feed.feed.get("description", ""),
            "image": parsed_feed.feed.image.href if 'image' in parsed_feed.feed else ""
        }

        # 5. Extract and Process Items
        items = []
        for entry in limited_entries:
            item = {
                "title": entry.get("title", ""),
                "pubDate": entry.get("published", ""),
                "link": entry.get("link", ""),
                "guid": entry.get("id", ""),
                "author": entry.get("author", ""),
                "thumbnail": "",
                "description": entry.get("summary", "") or entry.get("description", ""),
                "content": entry.get("content", [{"value": ""}])[0]["value"] if 'content' in entry else ""
            }
            
            # Add a hidden datetime object specifically to ensure accurate date sorting
            if 'published_parsed' in entry and entry.published_parsed:
                item['_datetime_obj'] = datetime.fromtimestamp(mktime(entry.published_parsed))
            else:
                item['_datetime_obj'] = datetime.min # Fallback for missing dates
                
            items.append(item)

        # 6. Sorting Logic
        is_reverse = True if order_dir.lower() == 'desc' else False

        if order_by == 'pubDate':
            # Sort by actual date object rather than string to prevent alphabetical sorting errors
            items = sorted(items, key=lambda x: x['_datetime_obj'], reverse=is_reverse)
        else:
            # Generic string sort for other keys (e.g., 'title', 'author')
            items = sorted(items, key=lambda x: str(x.get(order_by, "")).lower(), reverse=is_reverse)

        # Clean up the hidden datetime object before converting to JSON
        for item in items:
            item.pop('_datetime_obj', None)

        # 7. Construct Final Payload
        response_data = {
            "status": "ok",
            "feed": feed_info,
            "items": items
        }

        # Retornar una respuesta HTTP limpia con el Content-Type correcto para JSON
        return http.request.make_response(
            json.dumps(response_data, indent=4),
            headers=[('Content-Type', 'application/json')]
        )
