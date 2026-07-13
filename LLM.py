import pandas as pd

data = [
    {"Question": "What is an ecommerce website?", "Answer": "An ecommerce website is an online platform where customers can browse and purchase products or services."},
    {"Question": "How do I place an order?", "Answer": "Add products to your cart, proceed to checkout, enter your shipping details, and complete the payment."},
    {"Question": "What payment methods do you accept?", "Answer": "We accept credit cards, debit cards, UPI, net banking, and digital wallets."},
    {"Question": "Is Cash on Delivery available?", "Answer": "Cash on Delivery is available for selected locations and eligible products."},
    {"Question": "How can I track my order?", "Answer": "You can track your order using the tracking link provided in your order confirmation email or account."},
    {"Question": "How long does delivery take?", "Answer": "Standard delivery usually takes 3–7 business days depending on your location."},
    {"Question": "Can I cancel my order?", "Answer": "Yes, you can cancel your order before it is shipped."},
    {"Question": "How do I return a product?", "Answer": "Go to My Orders, select the product, and choose the Return option."},
    {"Question": "What is your refund policy?", "Answer": "Refunds are processed after the returned product passes quality inspection."},
    {"Question": "How long does it take to receive a refund?", "Answer": "Refunds are generally processed within 5–10 business days."},
    {"Question": "Can I exchange a product?", "Answer": "Yes, exchanges are available for eligible products."},
    {"Question": "Do you offer free shipping?", "Answer": "Free shipping is available on eligible orders above the minimum purchase amount."},
    {"Question": "How do I create an account?", "Answer": "Click Sign Up, enter your details, and verify your email or phone number."},
    {"Question": "I forgot my password. What should I do?", "Answer": "Click Forgot Password and follow the instructions to reset it."},
    {"Question": "Can I shop without creating an account?", "Answer": "Guest checkout may be available depending on the platform."},
    {"Question": "How do I update my address?", "Answer": "Go to Account Settings and update your saved addresses."},
    {"Question": "Can I change my delivery address after placing an order?", "Answer": "You can change it before the order is shipped."},
    {"Question": "How do I contact customer support?", "Answer": "You can contact support via chat, email, or phone."},
    {"Question": "Do you offer international shipping?", "Answer": "International shipping is available for selected countries."},
    {"Question": "How can I apply a coupon code?", "Answer": "Enter the coupon code during checkout before making the payment."},
    {"Question": "Why is my coupon not working?", "Answer": "The coupon may have expired or may not be applicable to your order."},
    {"Question": "Can I use multiple coupons?", "Answer": "Generally, only one coupon can be applied per order."},
    {"Question": "How do I know if an item is in stock?", "Answer": "The product page displays current stock availability."},
    {"Question": "What happens if an item is out of stock?", "Answer": "You can choose to receive a notification when it becomes available."},
    {"Question": "Can I pre-order products?", "Answer": "Yes, pre-order is available for selected items."},
    {"Question": "How do I write a product review?", "Answer": "Visit your completed order and submit a review for the purchased product."},
    {"Question": "Are product reviews verified?", "Answer": "Verified reviews come from customers who purchased the product."},
    {"Question": "Can I save products for later?", "Answer": "Yes, add them to your wishlist."},
    {"Question": "What is a wishlist?", "Answer": "A wishlist allows you to save products for future purchase."},
    {"Question": "How do I remove an item from my cart?", "Answer": "Open your cart and click Remove next to the item."},
    {"Question": "Can I modify the quantity in my cart?", "Answer": "Yes, adjust the quantity before checkout."},
    {"Question": "Why was my payment declined?", "Answer": "Check your payment details or contact your bank."},
    {"Question": "Is online payment secure?", "Answer": "Yes, secure encryption protects your payment information."},
    {"Question": "Do you save my card details?", "Answer": "Card details are securely managed according to payment gateway policies."},
    {"Question": "Can I get an invoice?", "Answer": "Yes, invoices are available in your order history."},
    {"Question": "How do I download my invoice?", "Answer": "Open the order details and click Download Invoice."},
    {"Question": "Do you offer gift wrapping?", "Answer": "Gift wrapping is available for selected products."},
    {"Question": "Can I send a gift directly?", "Answer": "Yes, enter the recipient's shipping address during checkout."},
    {"Question": "Do you have a loyalty program?", "Answer": "Yes, members can earn reward points on eligible purchases."},
    {"Question": "How do reward points work?", "Answer": "Reward points are earned on purchases and can be redeemed on future orders."},
    {"Question": "What are flash sales?", "Answer": "Flash sales are limited-time offers with discounted prices."},
    {"Question": "How do I subscribe to newsletters?", "Answer": "Enter your email in the newsletter subscription section."},
    {"Question": "Can I unsubscribe from emails?", "Answer": "Yes, click the unsubscribe link in any promotional email."},
    {"Question": "How do I report a damaged product?", "Answer": "Contact customer support with photos of the damaged item."},
    {"Question": "What if I receive the wrong product?", "Answer": "Request a replacement or return through My Orders."},
    {"Question": "How do I check product specifications?", "Answer": "Specifications are listed on each product page."},
    {"Question": "Can I compare products?", "Answer": "Yes, use the compare feature if available."},
    {"Question": "Do you sell refurbished products?", "Answer": "Some categories include certified refurbished products."},
    {"Question": "Are warranties included?", "Answer": "Warranty information is displayed on the product page."},
    {"Question": "How do I claim warranty?", "Answer": "Follow the warranty instructions provided with the product."},
    {"Question": "Can I schedule delivery?", "Answer": "Scheduled delivery is available in selected locations."},
    {"Question": "What shipping partners do you use?", "Answer": "We work with trusted courier partners for deliveries."},
    {"Question": "Can I track my shipment in real time?", "Answer": "Yes, tracking updates are available through the courier."},
    {"Question": "What if my package is delayed?", "Answer": "Check the tracking page or contact customer support."},
    {"Question": "What should I do if my package is lost?", "Answer": "Report the issue to customer support for investigation."},
    {"Question": "Do you offer same-day delivery?", "Answer": "Same-day delivery is available in select cities."},
    {"Question": "Do you offer next-day delivery?", "Answer": "Next-day delivery is available for eligible products."},
    {"Question": "Can I order in bulk?", "Answer": "Yes, bulk ordering options are available for selected products."},
    {"Question": "Do you provide GST invoices?", "Answer": "Yes, GST invoices are available for eligible purchases."},
    {"Question": "How do I update my profile?", "Answer": "Visit Account Settings to edit your profile information."},
    {"Question": "Can I delete my account?", "Answer": "Yes, contact customer support or use account settings if available."},
    {"Question": "How do I enable notifications?", "Answer": "Enable notifications in your account preferences."},
    {"Question": "Do you have a mobile app?", "Answer": "Yes, download our app from the Google Play Store or Apple App Store."},
    {"Question": "How do I search for products?", "Answer": "Use the search bar to find products by name or category."},
    {"Question": "Can I filter products?", "Answer": "Yes, filter by price, brand, rating, and other attributes."},
    {"Question": "Can I sort search results?", "Answer": "Yes, sort by popularity, price, newest, or ratings."},
    {"Question": "Do you offer price matching?", "Answer": "Price matching depends on the platform's policy."},
    {"Question": "How can I check order history?", "Answer": "Go to My Orders in your account."},
    {"Question": "Can I reorder previous purchases?", "Answer": "Yes, use the Buy Again option if available."},
    {"Question": "Do you offer subscriptions?", "Answer": "Subscription services are available for selected products."},
    {"Question": "Can I pause a subscription?", "Answer": "Yes, subscription management options are available in your account."},
    {"Question": "What currencies do you support?", "Answer": "Supported currencies depend on your selected region."},
    {"Question": "How do taxes apply?", "Answer": "Applicable taxes are calculated during checkout."},
    {"Question": "Do prices include taxes?", "Answer": "Depending on the region, prices may include or exclude taxes."},
    {"Question": "Can businesses purchase from your store?", "Answer": "Yes, business accounts are supported."},
    {"Question": "Do you provide customer support 24/7?", "Answer": "Support availability depends on the platform's operating hours."},
    {"Question": "Can I chat with a live agent?", "Answer": "Yes, live chat is available during support hours."},
    {"Question": "How do I report a technical issue?", "Answer": "Contact customer support with details of the issue."},
    {"Question": "Can I use gift cards?", "Answer": "Yes, gift cards can be redeemed during checkout."},
    {"Question": "How do I redeem a gift card?", "Answer": "Enter the gift card code at checkout."},
    {"Question": "What is your privacy policy?", "Answer": "Our privacy policy explains how your data is collected and used."},
    {"Question": "How do you protect customer data?", "Answer": "We use encryption and secure systems to protect customer information."},
    {"Question": "Can I opt out of marketing messages?", "Answer": "Yes, update your communication preferences."},
    {"Question": "Do you sell digital products?", "Answer": "Yes, selected digital products are available."},
    {"Question": "How do I download digital purchases?", "Answer": "Download links are available after payment confirmation."},
    {"Question": "Can I cancel a digital purchase?", "Answer": "Digital purchase cancellations depend on the refund policy."},
    {"Question": "What browsers are supported?", "Answer": "Most modern browsers are supported."},
    {"Question": "Why can't I log in?", "Answer": "Verify your credentials or reset your password."},
    {"Question": "Can I change my email address?", "Answer": "Yes, update it in Account Settings."},
    {"Question": "How do I verify my account?", "Answer": "Use the verification link sent to your email or phone."},
    {"Question": "What is order confirmation?", "Answer": "It confirms that your order has been successfully placed."},
    {"Question": "Will I receive order updates?", "Answer": "Yes, updates are sent via email, SMS, or app notifications."},
    {"Question": "Can I print my order receipt?", "Answer": "Yes, receipts can be downloaded and printed."},
    {"Question": "What if I entered the wrong address?", "Answer": "Contact support immediately before shipment."},
    {"Question": "Do you offer student discounts?", "Answer": "Student discounts are available during promotional periods."},
    {"Question": "Can I contact the seller directly?", "Answer": "Marketplace platforms may allow communication with sellers."},
    {"Question": "What is buyer protection?", "Answer": "Buyer protection helps safeguard eligible purchases."},
    {"Question": "How do I report fraud?", "Answer": "Immediately contact customer support with transaction details."},
    {"Question": "Can I shop from another country?", "Answer": "Yes, if international shipping is supported."},
    {"Question": "Why was my order canceled?", "Answer": "Orders may be canceled due to payment, stock, or verification issues."},

]

df = pd.DataFrame(data)

df.to_json("train_data.json",orient="records",indent=4)
#load out custom dataset
dataset=load_dataset("json",data_files="train_data.json")
print(dataset)
def formatting(data):
  return {"text":f"Question: {data['Question']} Answer: {data['Answer']}"}
dataset=dataset['train'].map(formatting)
print(dataset)
#tokenization
tokenizer = AutoTokenizer.from_pretrained(model_name)
tokenizer.pad_token=tokenizer.eos_token
def tokenize(prompt):
  result=tokenizer(prompt['text'],padding="max_length",truncation=True,max_length=128)
  result['labels']=result["input_ids"].copy()
  return result
dataset=dataset.map(tokenize)
print(dataset)
config=LoraConfig(
    r=8,
    lora_alpha=16,
    target_modules=["q_proj","v_proj"],
    bias="none",
    task_type="CAUSAL_LM"
)
model=get_peft_model(model,config)
print(model.print_trainable_parameters())
#Data collator
data_collator=DataCollatorForLanguageModeling(tokenizer,mlm=False)
#training arguments
training_args=TrainingArguments(
    output_dir="./outputs",
    num_train_epochs=5,
    per_device_train_batch_size=1,
    learning_rate=2e-4,
    logging_steps=1,
    save_strategy="steps",
    fp16=True
    )
trainer=Trainer(
    model=model,   args=training_args,
    train_dataset=dataset,   data_collator=data_collator
)
trainer.train()
model.save_pretrained("tinyllama_adapter")
tokenizer.save_pretrained("tinyllama_adapter")
print(f"\nTotal Questions: {len(df)}")