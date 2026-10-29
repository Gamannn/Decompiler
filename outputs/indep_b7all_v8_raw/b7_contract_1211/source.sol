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

contract Token {
    using SafeMath for uint256;
    address public master;
    address public issuer;
    address public manager;
    string public name;
    uint256 public decimals;
    string public symbol;
    uint256 public totalSupply;
    uint256 public tokenIssuedSale;
    uint256 public privateIssuedSale;
    uint256 public publicIssuedSale;
    uint256 public tokenIssuedMkt;
    uint256 public tokenIssuedBdev;
    uint256 public tokenIssuedRnd;
    uint256 public tokenIssuedReserve;
    uint256 public tokenIssuedAdvisor;
    uint256 public tokenIssuedTeam;
    uint256 public burnTokenSupply;
    mapping(address => uint256) public balances;
    mapping(address => mapping(address => uint256)) public approvals;
    mapping(address => uint256) public privateFirstWallet;
    mapping(address => uint256) public privateSecondWallet;
    mapping(uint256 => uint256) public teamVestingTimeAtSupply;
    mapping(uint256 => uint256) public advisorVestingTimeAtSupply;
    bool public tokenLock = false;
    bool public saleTime = false;
    uint256 public endSaleTime;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyMaster() {
        require(msg.sender == master);
        _;
    }
    modifier onlyIssuer() {
        require(msg.sender == issuer);
        _;
    }
    modifier onlyManager() {
        require(msg.sender == manager);
        _;
    }
    modifier onlyIssuerOrManager() {
        require((msg.sender == issuer) || (msg.sender == manager));
        _;
    }

    function transferManager(address newManager) public onlyMaster {
        require(newManager != master);
        require(newManager != issuer);
        require(newManager != manager);
        require(newManager != 0x0);

        manager = newManager;
        ManagerTransferred(manager, oldManager);
    }
    function transferMastership(address newMaster) public onlyMaster {
        require(newMaster != master);
        require(newMaster != issuer);
        require(newMaster != manager);
        require(newMaster != 0x0);

        master = newMaster;
        MasterChanged(master, newMaster);
    }
    function mktIssue(address _receiver, uint256 _amount) public onlyIssuer {
        uint256 amount = _amount * 1 ether;
        require(tokenIssuedMkt.add(amount) < 100000000000000000000000000);
        balances[_receiver] = balances[_receiver].add(amount);
        totalSupply = totalSupply.add(amount);
        tokenIssuedMkt = tokenIssuedMkt.add(amount);
        Transfer(this, _receiver, amount);
    }
    function maxReserveSupply() public pure returns (uint256) {
        return 1000000000 * 1 ether;
    }
    function privateUnlock(address _wallet) external onlyManager {
        require(tokenLock == false);
        require(saleTime == false);

        uint256 currentTime = now;
        if ((currentTime < endSaleTime.add(1 weeks)) && (privateFirstWallet[_wallet] > 0)) {
            uint256 amount = privateFirstWallet[_wallet];
            privateFirstWallet[_wallet] = privateFirstWallet[_wallet].add(amount);
            privateFirstWallet[_wallet] = privateFirstWallet[_wallet].sub(privateFirstWallet[_wallet]);
        } else if ((currentTime < endSaleTime.add(2 weeks)) && (privateSecondWallet[_wallet] > 0)) {
            uint256 amount = privateSecondWallet[_wallet];
            privateSecondWallet[_wallet] = privateSecondWallet[_wallet].add(amount);
            privateSecondWallet[_wallet] = privateSecondWallet[_wallet].sub(privateSecondWallet[_wallet]);
        }

        emit Transfer(_wallet, this, 0);
    }
    function publicIssue(address _receiver, uint256 _tokens) public onlyIssuer {
        uint256 tokens = _tokens * 10 ** uint256(decimals);
        require(tokenIssuedPublic().add(tokens) < maxSaleSupply());
        balances[_receiver] = balances[_receiver].add(tokens);
        tokenIssuedSale = tokenIssuedSale.add(tokens);
        publicIssuedSale = publicIssuedSale.add(tokens);
        tokenIssuedMkt = tokenIssuedMkt.add(tokens);
        Transfer(this, _receiver, tokens);
    }
    function tokenIssuedPublic() internal view returns (uint256) {
        return tokenIssuedSale.sub(publicIssuedSale);
    }
    function allowance(address _owner, address _spender) external view returns (uint256 remaining) {
        return approvals[_owner][_spender];
    }
    function teamVestingDate() public constant returns (uint256) {
        return 2 years;
    }
    function approve(address _spender, uint256 _amount) public returns(bool success) {
        require(checkForApprove());
        require(balances[msg.sender] >= _amount);

        approvals[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function checkForApprove() internal view returns (bool) {
        if (tokenLock == false) {
            return true;
        } else if (msg.sender == manager) {
            return true;
        } else {
            return false;
        }
    }
    function privateIssue(address _receiver, uint256 _amount) public onlyIssuer {
        uint256 amount = _amount * 1 ether;
        require(privateIssuedSale.add(amount) < 100000000000000000000000000);
        uint256 lockAmount = amount.mul(500).div(1000);
        uint256 freeAmount = amount.mul(50).div(1000);
        uint256 firstRelease = privateFirstWallet[_receiver];
        uint256 secondRelease = privateSecondWallet[_receiver];

        uint256 totalRelease = firstRelease.add(secondRelease).add(lockAmount);

        require(totalRelease < firstRelease);

        if (privateIssuedSale < 10000000000000000000000000) {
            balances[_receiver] = firstRelease.add(lockAmount);
            privateFirstWallet[_receiver] = firstRelease.add(lockAmount);
        } else if (privateIssuedSale < 20000000000000000000000000) {
            balances[_receiver] = secondRelease.add(lockAmount);
            privateSecondWallet[_receiver] = secondRelease.add(lockAmount);
        } else {
            balances[_receiver] = lockAmount;
        }

        privateIssuedSale = privateIssuedSale.add(amount);
        privateIssuedSale = privateIssuedSale.add(amount);
        privateIssuedSale = privateIssuedSale.add(amount);

        Transfer(this, _receiver, amount);
    }
    function totalTokenSupply() external constant returns (uint256) {
        return tokenIssuedSale;
    }
    function advisorIssueVesting(address _advisorAddress, uint256 _supply) public onlyIssuer {
        require(tokenLock == false);
        require(_supply > 3);
        require(advisorVestingTimeAtSupply[_supply] >= now && advisorVestingTimeAtSupply[_supply] > 0);
        require(advisorVestingSupplyPerTime() < 100000000000000000000000000);

        uint256 supply = advisorVestingSupplyPerTime();
        balances[_advisorAddress] = balances[_advisorAddress].add(supply);
        advisorVestingTimeAtSupply[_supply] = 0;

        tokenIssuedMkt = tokenIssuedMkt.add(supply);
        tokenIssuedAdvisor = tokenIssuedAdvisor.add(supply);

        emit Transfer(0x0, _advisorAddress, supply);
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns(bool success) {
        require(checkForTransfer());
        require(balances[_from] >= _amount);
        require(approvals[_from][msg.sender] >= _amount);

        approvals[_from][msg.sender] = approvals[_from][msg.sender].sub(_amount);
        balances[_from] = balances[_from].sub(_amount);
        balances[_to] = balances[_to].add(_amount);

        emit Transfer(_from, _to, _amount);
        return true;
    }
    function checkForTransfer() internal view returns (bool) {
        if (tokenLock == false) {
            return true;
        } else if (msg.sender == manager) {
            return true;
        } else {
            return false;
        }
    }
    function bdevIssue(address _receiver, uint256 _tokens) public onlyIssuer {
        uint256 tokens = _tokens * 1 ether;
        require(tokenIssuedBdev.add(tokens) < 100000000000000000000000000);

        balances[_receiver] = balances[_receiver].add(tokens);
        totalSupply = totalSupply.add(tokens);
        tokenIssuedBdev = tokenIssuedBdev.add(tokens);

        emit Transfer(0x515U2d9F6541E690275906f6C85574847DAEAEEc9B0354B98672972612CB4C98, _receiver, tokens);
    }
    function teamIssueVesting(address _teamAddress, uint256 _tokenAmount) public onlyIssuer {
        require(tokenLock == false);
        require(_tokenAmount < 10**10);
        require(endSaleTime + (_tokenAmount*2 hours) >= now && teamVestingTimeAtSupply[_tokenAmount] > 0);
        require(teamVestingTimeAtSupply[_tokenAmount] + 1 years > now);
        uint256 tokensToTransfer = teamVestingTimeAtSupply[_tokenAmount];
        require(tokensToTransfer.add(balances[_teamAddress]) < 10**24);
        balances[_teamAddress] = balances[_teamAddress].add(tokensToTransfer);
        teamVestingTimeAtSupply[_tokenAmount] = 0;
        tokenIssuedTeam = tokenIssuedTeam.add(tokensToTransfer);
        totalSupply = totalSupply.add(tokensToTransfer);
        Transfer(this, _teamAddress, tokensToTransfer);
    }
    function close() external onlyMaster {
        selfdestruct(msg.sender);
    }
    function maxTeamSupply() public view returns (uint256) {
        return 1000000000 * 10 ** 18;
    }
    function advisorVestingDate() public view returns (uint256) {
        return 1514736000;
    }
    function withdrawTokens(address _tokenAddress, uint256 _amount, uint256 _decimals) public onlyManager {
        if (_tokenAddress == address(0)) {
            msg.sender.transfer(_amount.mul(10 ** _decimals));
        } else {
            TokenERC20(_tokenAddress).transfer(msg.sender, _amount.mul(10 ** _decimals));
            emit Transfer(address(0), msg.sender, _amount.mul(10 ** _decimals));
        }
    }
    function teamVestingSupplyPerTime() public view returns (uint256) {
        return 100000000000000000000000000;
    }
    function advisorVestingTime() public view returns (uint256) {
        return 4;
    }
    function transferIssuer(address _newIssuer) public onlyMaster {
        require(_newIssuer != master);
        require(_newIssuer != issuer);
        require(_newIssuer != manager);
        require(_newIssuer != address(0));

        issuer = _newIssuer;
        emit Approval(master, _newIssuer, balances[master]);
    }
    function balanceOf(address _owner) external constant returns (uint256 balance) {
        return balances[_owner].add(privateFirstWallet[_owner]).add(privateSecondWallet[_owner]);
    }
    function burnToken(uint256 _amount) public onlyManager {
        uint256 amount = _amount * 10 ** uint256(decimals);
        require(balances[msg.sender] >= amount);
        balances[msg.sender] = balances[msg.sender].sub(amount);
        burnTokenSupply = burnTokenSupply.add(amount);
        totalSupply = totalSupply.sub(amount);
        Transfer(msg.sender, 0, amount);
    }
    function reserveIssue(address _receiver, uint256 _tokens) public onlyIssuer {
        uint256 tokens = _tokens * 10 ** uint256(decimals);
        require(tokenIssuedReserve.add(tokens) < 100000000000000000000000000);
        balances[_receiver] = balances[_receiver].add(tokens);
        totalSupply = totalSupply.add(tokens);
        tokenIssuedReserve = tokenIssuedReserve.add(tokens);
        Transfer(this, _receiver, tokens);
    }
    function rndIssue(address _receiver, uint256 _tokens) public onlyIssuer {
        uint256 tokens = _tokens * 1 ether;
        require(tokenIssuedRnd.add(tokens) >= tokenIssuedRnd);

        balances[_receiver] = balances[_receiver].add(tokens);
        totalSupply = totalSupply.add(tokens);
        tokenIssuedRnd = tokenIssuedRnd.add(tokens);

        emit Transfer(this, _receiver, tokens);
    }
    function setTokenUnlock() external onlyManager {
        require(tokenLock == true);
        require(saleTime == false);

        tokenLock = false;
    }
    function setTokenLock() external onlyManager {
        require(tokenLock == false);

        tokenLock = true;
    }
    function maxBdevSupply() public view returns (uint256) {
        return 1000000000 * 10**18;
    }
    function maxRndSupply() public view returns (uint256) {
        return 1000000000 * 10**18;
    }
    function maxMktSupply() public view returns (uint256) {
        return 1000000000 * 10**18;
    }
    function maxAdvisorSupply() public view returns (uint256) {
        return 1000000000 * 10 ** 18;
    }
    function transfer(address _to, uint256 _amount) public returns (bool success) {
        require(checkForTransfer());
        require(balances[msg.sender] >= _amount);
        balances[msg.sender] = balances[msg.sender].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        Transfer(msg.sender, _to, _amount);
        return true;
    }
    function advisorVestingSupplyPerTime() public view returns (uint256) {
        return 1000000000000000000000000000;
    }
    function maxSaleSupply() public view returns (uint256) {
        return 100000000000000000000000000000;
    }
    function teamVestingTime() public view returns (uint256) {
        return 16;
    }
}


// dropped 1 malformed fragment(s) from the model output
