import { test, expect } from '@playwright/test';
import { EcommercePage } from '../page-objects/EcommercePage';
import { testData } from '../fixtures/test-data';

test.describe('E-commerce Critical Flows', () => {
  let ecommercePage: EcommercePage;
  
  test.beforeEach(async ({ page }) => {
    ecommercePage = new EcommercePage(page);
    await ecommercePage.navigate();
  });
  
  test('ECOMM_001: Product search and filtering', async ({ page }) => {
    // Search for product
    await ecommercePage.searchFor('laptop');
    await expect(ecommercePage.searchResults).toHaveCount(10);
    
    // Apply filter
    await ecommercePage.applyFilter('price', 'under $500');
    await expect(ecommercePage.filteredResults).toBeVisible();
    
    // Verify price range
    const prices = await ecommercePage.getProductPrices();
    prices.forEach(price => {
      expect(Number(price)).toBeLessThan(500);
    });
  });
  
  test('ECOMM_002: Add to cart with validation', async ({ page }) => {
    // Select product
    await ecommercePage.selectProduct('Gaming Laptop');
    
    // Add to cart
    await ecommercePage.addToCart();
    
    // Verify cart update
    await expect(ecommercePage.cartCount).toHaveText('1');
    await expect(ecommercePage.successMessage).toHaveText('Added to cart');
    
    // Go to cart
    await ecommercePage.viewCart();
    await expect(ecommercePage.cartItem).toContainText('Gaming Laptop');
  });
  
  test('ECOMM_003: Checkout form validation negative tests', async ({ page }) => {
    await ecommercePage.proceedToCheckout();
    
    // Try submitting empty form
    await ecommercePage.submitCheckout();
    await expect(ecommercePage.emailError).toBeVisible();
    await expect(ecommercePage.addressError).toBeVisible();
    
    // Invalid email
    await ecommercePage.fillCheckoutField('email', 'invalid');
    await expect(ecommercePage.emailError).toHaveText('Valid email required');
    
    // Valid data
    await ecommercePage.fillCheckoutForm(testData.validCustomer);
    await expect(ecommercePage.submitButton).toBeEnabled();
  });
  
  test('ECOMM_004: Network resilience during checkout', async ({ page, context }) => {
    await ecommercePage.addToCart();
    await ecommercePage.proceedToCheckout();
    await ecommercePage.fillCheckoutForm(testData.validCustomer);
    
    // Simulate network failure
    await context.setOffline(true);
    await ecommercePage.submitCheckout();
    
    // Verify retry mechanism
    await expect(ecommercePage.retryMessage).toBeVisible();
    await expect(ecommercePage.submitButton).toBeEnabled();
    
    // Restore network
    await context.setOffline(false);
    await ecommercePage.submitCheckout();
    await expect(ecommercePage.orderConfirmation).toBeVisible();
  });
});