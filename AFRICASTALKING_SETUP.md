# Africa's Talking SMS Setup Guide

## 🆓 Free SMS Credits

Africa's Talking offers **free SMS credits** for new accounts, making it perfect for testing and small-scale applications!

## 📋 Setup Steps

### 1. Create Africa's Talking Account
1. Go to [Africa's Talking](https://africastalking.com/)
2. Click "Get Started" or "Sign Up"
3. Create your account (it's free!)
4. Verify your email address

### 2. Get Your Credentials
1. Log in to your Africa's Talking dashboard
2. Go to "API Key" section
3. Copy your:
   - **Username** (usually your app name)
   - **API Key** (your secret key)

### 3. Configure Your App
1. Copy your credentials to your `.env` file:
```env
AFRICASTALKING_USERNAME=your_username_here
AFRICASTALKING_API_KEY=your_api_key_here
```

### 4. Test Your Setup
1. Run your Flask app: `python app.py`
2. You should see: "✅ Africa's Talking SMS client initialized successfully"
3. Add a medication and test the SMS functionality

## 💰 Pricing

### Free Tier
- **Free credits** for new accounts
- Perfect for testing and development

### Pay-as-you-go
- **Very affordable rates**: $0.01-0.05 per SMS
- No monthly fees
- Pay only for what you use

### Regional Pricing
- **Kenya**: ~$0.01 per SMS
- **Nigeria**: ~$0.02 per SMS
- **Ghana**: ~$0.02 per SMS
- **Other African countries**: Varies by region

## 🔧 Troubleshooting

### Common Issues

1. **"Credentials not found" error**
   - Check your `.env` file has the correct variables
   - Ensure no extra spaces in the values

2. **SMS not sending**
   - Verify your phone number format: `+254712345678`
   - Check your Africa's Talking account has credits
   - Ensure the phone number is valid

3. **API errors**
   - Check your API key is correct
   - Ensure your account is active
   - Contact Africa's Talking support if needed

## 📱 SMS Features

### What You Get
- ✅ **Reliable delivery** across Africa
- ✅ **Delivery reports** for each SMS
- ✅ **Bulk SMS** capabilities
- ✅ **Scheduled SMS** (future feature)
- ✅ **Two-way SMS** (reply handling)

### Message Format
```
💊 MedReminder: Time to take Aspirin (100mg) at 08:00. Reply 'TAKEN' to confirm.
```

## 🚀 Production Deployment

### For Production Use
1. **Get a dedicated number** (optional)
2. **Set up webhooks** for delivery reports
3. **Implement reply handling** for user confirmations
4. **Add SMS templates** for better formatting

### Best Practices
- Always include country code in phone numbers
- Test with real phone numbers before deployment
- Monitor your SMS credits regularly
- Implement error handling for failed SMS

## 📞 Support

- **Documentation**: [Africa's Talking Docs](https://docs.africastalking.com/)
- **Support**: Available through your dashboard
- **Community**: Active developer community

## 🎯 Benefits Over WhatsApp

1. **No app required** - works on any phone
2. **Higher delivery rates** - especially in rural areas
3. **Lower costs** - much cheaper than WhatsApp Business API
4. **Better reliability** - SMS is more dependable
5. **Wider reach** - works on all mobile networks

---

**Ready to get started?** Follow the setup steps above and you'll have free SMS reminders working in minutes! 🎉
