import React from 'react';
import Layout from './components/Layout';
import WelcomeBanner from './components/WelcomeBanner';
import OnboardingForm from './components/OnboardingForm';

function App() {
  return (
    <Layout>
      <WelcomeBanner userName="Usuario" />
      <OnboardingForm />
    </Layout>
  );
}

export default App;
