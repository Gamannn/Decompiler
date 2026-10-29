pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

interface IERC20Token {

    function totalSupply() public view returns (uint256);

    function balanceOf(address _who) public view returns (uint256);

    function allowance(address _owner, address _spender)
        public view returns (uint256);

    function transfer(address _to, uint256 _value) public returns (bool);

    function transferFrom(address _from, address _to, uint256 _value)
        public returns (bool);

    function approve(address _spender, uint256 _value)
        public returns (bool);

    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );

    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
}

interface BountyRegistryInterface {
    function proposeBountyTransfer(address _to, uint256 _value) external returns (bool success);
    function rejectBountyTransfer(address _from) external returns (bool success);
    function approveBountyTransfer(address _from) external returns (bool success);
    function getRemainingTokens() external view returns (uint256 remainingTokens);
}

interface PartnerRegistryInterface {
    function proposePartnerAllocation(address _partnerAddress, uint256 _tokensToAllocate) external returns (bool success);
    function rejectPartnerAllocation(address _partnerAddress) external returns (bool success);
    function approvePartnerAllocation(address _partnerAddress) external returns (bool success);
    function getRemainingTokens() external view returns (uint256 remainingTokens);
}

interface CompanyRegistryInterface {
    function proposeCompanyAllocation(address _companyAddress, uint256 _tokensToAllocate) external returns (bool success);
    function rejectCompanyAllocation(address _companyAddress) external returns (bool success);
    function approveCompanyAllocation(address _companyAddress) external returns (bool success);
    function getRemainingTokens() external view returns (uint256 remainingTokens);
}

interface PauseProposalRegistryInterface {
    function proposePauseChange(bool _newPausedState) external returns (bool success);
    function rejectPauseChange() external returns (bool success);
    function approvePauseChange() external returns (bool success);
    function getRemainingTokens() external view returns (uint256 remainingTokens);
}

interface BountyInterface {
    function createBounty(address _recipient, uint256 _amount) external;
}

interface BountyProposalInterface {
    function proposeBountyTransfer(address _to, uint256 _value) external;
}

interface PartnerAllocationProposalInterface {
    function approvePartnerAllocation(address _partnerAddress) external;
}

interface IPartnerAllocationProposal {
    function proposePartnerAllocation(address _partnerAddress, uint256 _tokensAmount) external payable;
    function rejectPartnerAllocation() external;
}

interface ERC20Interface {
    function totalSupply() external view returns (uint256);

    function balanceOf(address _owner) external view returns (uint256);

    function transfer(address _to, uint256 _value) external returns (bool);

    function transferFrom(address _from, address _to, uint256 _value) external returns (bool);

    function approve(address _spender, uint256 _value) external returns (bool);

    function allowance(address _owner, address _spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract ExpyToken {
    using SafeMath for uint256;
    string constant public name = "Expy Token";
    string constant public symbol = "EXY";
    uint8 constant public decimals = 18;
    uint256 constant public totalSupply = 1000000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_BOUNTY = 10000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_COMPANY_ALLOCATION = 10000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PARTNER_ALLOCATION = 10000000 * (10 ** uint256(decimals));
    uint256 constant private MIN_TOKENS_FOR_TRANSFER = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_TRANSFER = 100000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_CHANGE = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MIN_TOKENS_FOR_ALLOCATIONS = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_ALLOCATIONS = 10000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_REJECT = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_APPROVE = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_PROPOSAL = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_APPROVAL = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_APPROVAL_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_APPROVAL_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_APPROVAL_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_APPROVAL_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_APPROVAL_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_APPROVAL_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_APPROVAL_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));
    uint256 constant private MAX_TOKENS_FOR_PAUSE_APPROVAL_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION_REJECTION = 1000000 * (10 ** uint256(decimals));

    function pauseProposer()
        external
        view
        returns (address)
    {
        return companyAllocationProposalApprover();
    }
    function approve(address _spender, uint256 _value)
        public
        returns (bool success)
    {

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function getRemainingCompanyTokensAllocation()
        external
        view
        returns (uint256)
    {
        return MAX_TOKENS_FOR_COMPANY_ALLOCATION.sub(companyAllocationTotal());
    }
    function IS_SIGNATORY(address _signatory)
        external
        view
        returns (bool)
    {
        return signatories[_signatory];
    }
    function transferFrom(address _from, address _to, uint256 _value) external returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);

        Transfer(_from, _to, _value);
        ERC20TokenTransfer(_from, _to, _value);

        return true;
    }
    function approveBountyTransfer(address _to) external {
        require(IS_SIGNATORY(msg.sender));

        uint256 tokensLeft = BountyRegistryInterface(BountyRegistry).getRemainingTokens();
        require(tokensLeft > 0);

        require(_to != address(0));
        require(_to != msg.sender);

        require(tokensLeft.add(_to.balance) > _to.balance);

        require(tokensLeft < MAX_TOKENS_FOR_BOUNTY_TRANSFER);

        require(_to.send(this.balance));

        BountyRegistryInterface(BountyRegistry).proposeBountyTransfer(_to, tokensLeft);
    }
    function getRemainingPartnerTokensAllocation() public view returns (uint256 remainingTokens) {
        return PartnerRegistryInterface(PartnerRegistry).getRemainingTokens();
    }
    function claimTokens() external {
        require(now > INIT_DATE + 1 years);

        require(msg.sender == owner || msg.sender == bountyRegistry || msg.sender == partnerRegistry || msg.sender == companyRegistry || msg.sender == pauseProposalRegistry);

        uint256 tokensLeft = 0;

        if (msg.sender == owner) {
            tokensLeft = balances[owner];
        } else if (msg.sender == bountyRegistry) {
            tokensLeft = BountyRegistryInterface(BountyRegistry).getRemainingTokens();
        } else if (msg.sender == partnerRegistry) {
            tokensLeft = PartnerRegistryInterface(PartnerRegistry).getRemainingTokens();
        } else if (msg.sender == companyRegistry) {
            tokensLeft = CompanyRegistryInterface(CompanyRegistry).getRemainingTokens();
        } else if (msg.sender == pauseProposalRegistry) {
            tokensLeft = PauseProposalRegistryInterface(PauseProposalRegistry).getRemainingTokens();
        }

        require(tokensLeft > 0);

        require(msg.sender.send(this.balance));

        if (msg.sender == owner) {
            balances[owner] = balances[owner].sub(tokensLeft);
            balances[this] = balances[this].add(tokensLeft);
            Transfer(owner, this, tokensLeft);
        } else if (msg.sender == bountyRegistry) {
            BountyRegistryInterface(BountyRegistry).rejectBountyTransfer(msg.sender);
        } else if (msg.sender == partnerRegistry) {
            PartnerRegistryInterface(PartnerRegistry).rejectPartnerAllocation(msg.sender);
        } else if (msg.sender == companyRegistry) {
            CompanyRegistryInterface(CompanyRegistry).rejectCompanyAllocation(msg.sender);
        } else if (msg.sender == pauseProposalRegistry) {
            PauseProposalRegistryInterface(PauseProposalRegistry).rejectPauseChange();
        }
    }
    function rejectCompanyAllocation(address _allocationRecipient) external {
        require(IS_SIGNATORY(msg.sender));

        BountyInterface bountyContract = BountyInterface(0xBd95217800000000000000000000000000000000);

        bountyContract.createBounty(_allocationRecipient, MAX_TOKENS_FOR_REJECT);
    }
    function getRemainingBountyTokens() public view returns (uint256 remainingTokens) {
        return MAX_TOKENS_FOR_BOUNTY.sub(getBountyTransfers(totalSupply));
    }
    function paused() public view returns (bool currentlyPaused) {
        return pausedState;
    }
    function proposeBountyTransfer(address _to, uint256 _value) external {
        require(IS_SIGNATORY(msg.sender));

        require(_to != address(this) && _to != address(0x0));

        require(_value >= MIN_TOKENS_FOR_TRANSFER && _value <= MAX_TOKENS_FOR_TRANSFER);

        BountyProposalInterface bountyProposalContract = BountyProposalInterface(proposalContracts[0]);
        bountyProposalContract.proposeBountyTransfer(_to, _value);
    }
    function approvePartnerAllocation(address _partnerAddress) external {
        require(IS_SIGNATORY(msg.sender));

        PartnerAllocationProposalInterface partnerAllocationProposalContract = PartnerAllocationProposalInterface(proposalContracts[2]);
        partnerAllocationProposalContract.approvePartnerAllocation(_partnerAddress);
    }
    function balanceOf(address _owner) external view returns (uint256);
    function proposeCompanyAllocation(address _to, uint256 _value) external {
    	require(IS_SIGNATORY(msg.sender));

    	assert(msg.data.length == 68);

    	ERC20Interface companyAllocationsContract = ERC20Interface(address(companyAllocationsAddress));

    	companyAllocationsContract.proposeAllocation(_to, _value);
    }
    function circulatingSupply() external view returns (uint256) {
    	return totalSupply.sub(balanceOf(0x0));
    }
    function rejectPartnerAllocation(address _partnerAddress) external {
        require(IS_SIGNATORY(msg.sender));

        IPartnerAllocationProposal(_partnerAddress).rejectPartnerAllocation();
    }
    function proposePartnerAllocation(address _partnerAddress, uint256 _tokensAmount) external {
        require(IS_SIGNATORY(msg.sender));

        assembly {
            if iszero(eq(calldatasize, 100)) { revert(0, 0) }
        }

        PartnerAllocationProposal partnerAllocationProposal = PartnerAllocationProposal(partnerAllocationProposalContract);

        partnerAllocationProposal.propose(_partnerAddress, msg.sender, _tokensAmount);
    }
    function transfer(address _toAddress, uint256 _amountOfTokens) public returns (bool) {
        require(paused == false);

        return ERC20Token.transfer(_toAddress, _amountOfTokens);
    }
    function erc20TokenTransfer(ERC20Interface tokenContract, address beneficiary) external {
        require(IS_SIGNATORY(msg.sender));

        uint256 amount = tokenContract.balanceOf(this);
        tokenContract.transfer(beneficiary, amount);
    }
    function INIT_DATE() public view returns (uint256) {
        return initDate;
    }
    function rejectBountyTransfer(address _recipient) external {
        require(IS_SIGNATORY(msg.sender));

        BountyTransferProposal(_recipient).reject();
    }
    function transfer(address _to, uint256 _value, bytes _data) public returns (bool success) {
        require(paused == false);

        return super.transfer(_to, _value, _data);
    }
    function proposePauseChange(bool _newState) external {
        require(IS_SIGNATORY(msg.sender));

        require(paused != _newState);

        require(pauseProposer == address(0));

        pauseProposer = msg.sender;
    }
    function approveCompanyAllocation(IERC20Token _token) external {
        require(IS_SIGNATORY(msg.sender));

        _token.approve(this, MAX_TOKENS_FOR_ALLOCATIONS);
    }
    function approvePauseChange(bool _newPauseState) external {
        require(IS_SIGNATORY(msg.sender));

        require(paused != _newPauseState);

        require(pauseProposer != address(0x0));
        require(pauseProposer != msg.sender);

        paused = _newPauseState;

        PauseStateChanged(paused);
    }
    function getPartnerAllocation(uint256 _proposalId) public view returns (
        address partnerAddress,
        uint256 tokensAmount,
        uint256 proposalDate,
        uint256 votesForCount,
        uint256 votesAgainstCount,
        bool executed
    ) {
        IPartnerAllocationProposal partnerAllocationProposalContract = IPartnerAllocationProposal(partnerAllocationsProposalContractAddress);

        (
            partnerAddress,
            tokensAmount,
            proposalDate,
            votesForCount,
            votesAgainstCount,
            executed
        ) = partnerAllocationProposalContract.getPartnerAllocationProposal(_proposalId);
    }
    function allowance(address _owner, address _spender) external view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function rejectPauseChange(bool _newPausedState) external {
        require(IS_SIGNATORY(msg.sender));

        require(paused != _newPausedState);

        paused = false;
    }
}


// dropped 2 malformed fragment(s) from the model output
