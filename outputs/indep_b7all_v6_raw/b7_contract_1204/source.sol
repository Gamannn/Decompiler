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
    function transfer(address _to, uint256 _amount) external returns (bool success);

    function transferFrom(address _from, address _to, uint256 _amount) external returns (bool success);
}

interface IPartnerAllocation {
    function getRemainingTokens() external view returns (uint256);
}

interface PartnerInterface {
    function getRemainingTokensAllocation() external view returns (uint256);
}

contract PartnerContract {
    function allocateToPartner(address beneficiary, uint256 tokenAmount) external;
}

interface ERC20Interface {
    function transfer(address to, uint256 value) external returns (bool success);
    function transferFrom(address from, address to, uint256 value) external returns (bool success);
    function approve(address spender, uint256 value) external returns (bool success);
    function allowance(address owner, address spender) external constant returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
}

interface CompanyAllocationInterface {
    function proposeAllocation(address beneficiary, uint256 value) external;
    function rejectAllocation(address beneficiary) external;
    function approveAllocation(address beneficiary) external;
}

interface BountyInterface {
    function proposeBountyTransfer(address beneficiary, uint256 value) external;
    function rejectBountyTransfer(address beneficiary) external;
    function approveBountyTransfer(address beneficiary) external;
    function getBountyTransfers(uint256 page) external view returns (
        uint256 count,
        address[] beneficiaries,
        uint256[] values,
        uint256 status,
        uint256 timestamp,
        uint256 page
    );
}

contract ExpyToken {
    using SafeMath for uint256;
    string public constant name = "Expy Token";
    string public constant symbol = "EXY";
    uint8 public constant decimals = 18;
    uint256 public constant totalSupply = 1000000000 * 1 ether;
    uint256 public circulatingSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    mapping(address => bool) public IS_SIGNATORY;
    bool public paused = false;
    address public pauseProposer;
    address public bountyAddress;
    address public companyAddress;
    address public partnerAddress;
    uint256 public INIT_DATE;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Pause();
    event Unpause();
    modifier onlySignatory() {
        require(IS_SIGNATORY[msg.sender]);
        _;
    }
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused() {
      require(paused);
      _;
    }
    event BountyTransferProposal(address recipient, uint256 amount);

    function getCompanyAllocation(uint256 _allocationID) public view returns (uint256 amount, uint256 date, uint8 status, address beneficiary) {
        IERC20Token tokenContract = IERC20Token(companyAddress);
        (amount, date, status, beneficiary) = tokenContract.getAllocation(_allocationID);
    }
    function approve(address _spender, uint256 _amount) public returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function getRemainingCompanyTokensAllocation() external view returns (uint256) {
        return IPartnerAllocation(companyAddress).getRemainingTokens();
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {
        require(_to != address(0));
        require(balances[_from] >= _amount);
        require(allowed[_from][msg.sender] >= _amount);

        balances[_from] -= _amount;
        allowed[_from][msg.sender] -= _amount;
        balances[_to] += _amount;

        emit Transfer(_from, _to, _amount);
        emit Transfer(_from, _to, _amount);

        return true;
    }
    function approveBountyTransfer(address _spender) external onlySignatory {
        BountyInterface bountyContract = BountyInterface(bountyAddress);

        uint256 remainingTokens = getRemainingBountyTokens();

        bool success = bountyContract.approve(_spender, 0);
        require(success);

        success = bountyContract.approve(_spender, remainingTokens);
        require(success);
    }
    function getRemainingPartnerTokensAllocation() public view returns (uint256) {
        return PartnerInterface(partnerAddress).getRemainingTokensAllocation();
    }
    function claimTokens() external {
        require(now > INIT_DATE + 1 years);

        uint256 remainingTokens = totalSupply.sub(circulatingSupply);

        balances[companyAddress] = balances[companyAddress].add(remainingTokens.mul(1).div(10));
        balances[bountyAddress] = balances[bountyAddress].add(remainingTokens.mul(1).div(10));
        balances[partnerAddress] = balances[partnerAddress].add(remainingTokens.mul(1).div(10));

        circulatingSupply = circulatingSupply.add(remainingTokens.mul(7).div(10));
    }
    function rejectCompanyAllocation(address _companyAddress) external onlySignatory {
        CompanyAllocationProposal(_companyAddress).reject();
    }
    function getRemainingBountyTokens() public view returns (uint256 remainingTokens) {
        return getRemainingTokens(1000000 * 1 ether);
    }
    function getRemainingTokens(uint256 tokensToAllocate) internal view returns (uint256 remainingTokens) {
        return totalSupply.sub(tokensToAllocate).sub(circulatingSupply);
    }
    function proposeBountyTransfer(address _recipient, uint256 _amount) external onlySignatory {
        require(msg.data.length == 4 + 32 + 32);

        BountyTransferProposal(_recipient, _amount);
    }
    function approvePartnerAllocation(address _partner) external onlySignatory {
        PartnerAllocation pa = PartnerAllocation(partnerAddress);
        pa.approve(_partner);
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function proposeCompanyAllocation(address _beneficiary, uint256 _amount) external onlySignatory {
        require(msg.data.length == 4 + 32 + 32);

        CompanyAllocationProposal(companyAddress).propose(_beneficiary, _amount);
    }
    function rejectPartnerAllocation(address _partner) external onlySignatory {
        PartnerToken(_partner).rejectAllocation();
    }
    function proposePartnerAllocation(address beneficiary, uint256 tokenAmount) public onlySignatory {
        PartnerContract partnerContract = PartnerContract(partnerAddress);
        partnerContract.allocateToPartner(beneficiary, tokenAmount);
    }
    function transfer(address _to, uint256 _amount) external whenNotPaused returns (bool success) {
        return super.transfer(_to, _amount);
    }
    function erc20TokenTransfer(address _tokenContract, address _to) external onlySignatory {
        ERC20Interface token = ERC20Interface(_tokenContract);

        token.transfer(_to, token.balanceOf(this));
    }
    function rejectBountyTransfer(address _recipient) external onlySignatory {
        BountyInterface(bountyAddress).reject(_recipient);
    }
    function transfer(address _to, uint256 _value, bytes _data) public whenNotPaused returns (bool success) {
        return super.transfer(_to, _value, _data);
    }
    function proposePauseChange(bool newPauseState) external onlySignatory {
        require(paused != newPauseState);
        require(pauseProposer == 0x0);

        pauseProposer = msg.sender;
    }
    function approveCompanyAllocation(address beneficiary) public onlySignatory {
        CompanyAllocationInterface(companyAddress).approveAllocation(beneficiary);
    }
    function approvePauseChange(bool _newPauseState) external onlySignatory {
        require(paused != _newPauseState);
        require(pauseProposer != 0x0);
        require(msg.sender != pauseProposer);

        paused = _newPauseState;
        emit Pause();
    }
    function getPartnerAllocation(uint256 _allocationId) public view returns (
        uint256 amount,
        address beneficiary,
        uint256 date,
        uint256 duration,
        uint256 status
    ) {
        IERC20Token tokenContract = IERC20Token(partnerAddress);
        return tokenContract.getAllocation(_allocationId);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function getBountyTransfers(uint256 page) public view returns (
        uint256 count,
        address[] beneficiaries,
        uint256[] values,
        uint256 status,
        uint256 timestamp,
        uint256 page
    ) {
        return BountyInterface(bountyAddress).getBountyTransfers(page);
    }
    function rejectPauseChange(bool _newState) external onlySignatory {
        require(paused != _newState);
        paused = false;
    }
}

