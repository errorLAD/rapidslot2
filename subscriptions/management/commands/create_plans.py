from django.core.management.base import BaseCommand
from subscriptions.models import SubscriptionPlan
import json


class Command(BaseCommand):
    help = 'Create default subscription plans (Free and Pro)'

    def handle(self, *args, **options):
        # Create Free Plan
        free_plan, created = SubscriptionPlan.objects.get_or_create(
            plan_type='free',
            defaults={
                'name': 'Free',
                'price_monthly': 0,
                'max_appointments_per_month': 5,
                'max_services': 3,
                'features': {
                    'appointments_per_month': 5,
                    'services': 3,
                    'basic_booking': True,
                    'email_notifications': True,
                    'basic_dashboard': True,
                    'customer_management': True,
                    'sms_notifications': False,
                    'custom_domain': False,
                    'api_access': False,
                    'advanced_analytics': False,
                    'priority_support': False,
                    'google_calendar_sync': False,
                    'whatsapp_notifications': False,
                    'unlimited_appointments': False,
                    'unlimited_services': False,
                    'custom_branding': False,
                    'advanced_reporting': False,
                    'bulk_sms': False,
                    'team_management': False,
                },
                'is_active': True,
                'display_order': 1,
            }
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS('✅ Free plan created successfully'))
        else:
            self.stdout.write(self.style.WARNING('ℹ️ Free plan already exists'))

        # Create Pro Plan
        pro_plan, created = SubscriptionPlan.objects.get_or_create(
            plan_type='pro',
            defaults={
                'name': 'Pro',
                'price_monthly': 5,
                'max_appointments_per_month': None,  # Unlimited
                'max_services': None,  # Unlimited
                'features': {
                    'appointments_per_month': 'Unlimited',
                    'services': 'Unlimited',
                    'basic_booking': True,
                    'email_notifications': True,
                    'basic_dashboard': True,
                    'customer_management': True,
                    'sms_notifications': True,
                    'custom_domain': True,
                    'api_access': True,
                    'advanced_analytics': True,
                    'priority_support': True,
                    'google_calendar_sync': True,
                    'whatsapp_notifications': True,
                    'unlimited_appointments': True,
                    'unlimited_services': True,
                    'custom_branding': True,
                    'advanced_reporting': True,
                    'bulk_sms': True,
                    'team_management': True,
                },
                'is_active': True,
                'display_order': 2,
            }
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS('✅ Pro plan created successfully'))
        else:
            self.stdout.write(self.style.WARNING('ℹ️ Pro plan already exists'))

        # Display current plans
        self.stdout.write('\n📋 Current Subscription Plans:')
        for plan in SubscriptionPlan.objects.filter(is_active=True).order_by('display_order'):
            status = '✅ Active' if plan.is_active else '❌ Inactive'
            self.stdout.write(
                f'  • {plan.name} ({plan.plan_type}) - ₹{plan.price_monthly}/month - {status}'
            )
