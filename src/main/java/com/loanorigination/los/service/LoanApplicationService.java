package com.loanorigination.los.service;

import com.loanorigination.los.entity.LoanApplication;
import com.loanorigination.los.repository.LoanApplicationRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Optional;

@Service
public class LoanApplicationService {

    @Autowired
    private LoanApplicationRepository loanApplicationRepository;

    public List<LoanApplication> getAllLoanApplications() {
        return loanApplicationRepository.findAll();
    }

    public Optional<LoanApplication> getLoanApplicationById(Long id) {
        return loanApplicationRepository.findById(id);
    }

    public LoanApplication createLoanApplication(LoanApplication loanApplication) {
        // Initial status for a new loan application
        loanApplication.setStatus("PENDING");
        return loanApplicationRepository.save(loanApplication);
    }

    public LoanApplication updateLoanApplication(Long id, LoanApplication loanApplicationDetails) {
        LoanApplication loanApplication = loanApplicationRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Loan Application not found for this id :: " + id));

        loanApplication.setApplicantName(loanApplicationDetails.getApplicantName());
        loanApplication.setLoanAmount(loanApplicationDetails.getLoanAmount());
        loanApplication.setStatus(loanApplicationDetails.getStatus());

        return loanApplicationRepository.save(loanApplication);
    }

    public void deleteLoanApplication(Long id) {
        loanApplicationRepository.deleteById(id);
    }
}