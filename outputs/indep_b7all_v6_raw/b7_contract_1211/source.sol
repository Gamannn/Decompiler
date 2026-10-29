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
    mapping(address => uint256) public teamVestingTimeAtSupply;
    mapping(address => uint256) public advisorVestingTimeAtSupply;
    bool public tokenLock = false;
    bool public saleTime = false;
    uint256 public endSaleTime;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Burn(address indexed burner, uint256 value);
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
    modifier onlyTokenLocked() {
        require(tokenLock);
        _;
    }
    modifier onlyTokenUnlocked() {
        require(!tokenLock);
        _;
    }
    modifier onlySaleClosed() {
        require(saleTime);
        _;
    }
    modifier onlySaleOpen() {
        require(!saleTime);
        _;
    }

    function transferManager(address newManager) public onlyMaster {
        require(newManager != master);
        require(newManager != issuer);
        require(newManager != manager);
        require(newManager != 0x0);

        manager = newManager;
        Approval(manager, issuer, approvals[manager][issuer]);
    }
    function transferMastership(address newMaster) public onlyMaster {
        require(newMaster != master);
        require(newMaster != issuer);
        require(newMaster != manager);
        require(newMaster != 0x0);

        master = newMaster;
        MasterChanged(master, msg.sender);
    }
    function MasterChanged(address currentMaster, address previousMaster) internal;
    function mktIssue(address _receiver, uint256 _amount) external onlyIssuer {
        uint256 amount = _amount * 1 ether;
        require(amount.add(tokenIssuedMkt) < 100000000000000000000);

        balances[_receiver] = balances[_receiver].add(amount);
        tokenIssuedMkt = tokenIssuedMkt.add(amount);
        tokenIssuedSale = tokenIssuedSale.add(amount);

        emit Transfer(issuer, _receiver, amount);
    }
    function maxReserveSupply() public view returns (uint256) {
        return 100000000000000000000000000;
    }
    function privateUnlock(address _wallet) external onlyManager onlyTokenLocked onlyTokenUnlocked {
        uint256 nowTime = block.timestamp;
        if(nowTime < endSaleTime.add(1 weeks) && privateFirstWallet[_wallet] > 0){
            privateFirstWallet[_wallet] = privateFirstWallet[_wallet].add(privateFirstWallet[_wallet]);
            privateFirstWallet[_wallet] = privateFirstWallet[_wallet].sub(privateFirstWallet[_wallet]);
        }else if(nowTime < endSaleTime.add(2 weeks) && privateSecondWallet[_wallet] > 0){
            privateSecondWallet[_wallet] = privateSecondWallet[_wallet].add(privateSecondWallet[_wallet]);
            privateSecondWallet[_wallet] = privateSecondWallet[_wallet].sub(privateSecondWallet[_wallet]);
        }
        emit Transfer(_wallet, _wallet, 0);
    }
    function publicIssue(address _receiver, uint256 _amount) external onlyIssuer {
        uint256 amount = _amount * 1 ether;
        require(publicIssuedSale.add(amount) < 100000000000000000000000000);

        balances[_receiver] = balances[_receiver].add(amount);
        publicIssuedSale = publicIssuedSale.add(amount);
        tokenIssuedSale = tokenIssuedSale.add(amount);
        publicIssuedSale = publicIssuedSale.add(amount);
        Transfer(this, _receiver, amount);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return approvals[_owner][_spender];
    }
    function teamVestingDate() view public returns (uint256) {
        return 1514736000;
    }
    function approve(address _spender, uint256 _amount) public onlyTokenUnlocked returns(bool success) {
        require(balances[msg.sender] >= _amount);
        approvals[msg.sender][_spender] = _amount;
        emit Approval(msg.sender, _spender, _amount);
        return true;
    }
    function privateIssue(address _receiver, uint256 _amount) external onlyIssuer {

        uint256 amount = _amount * 1 ether;

        require(totalSupply.add(amount) > totalSupply);

        uint256 firstAmount = amount.mul(500).div(1000);
        uint256 secondAmount = amount.mul(100).div(1000);
        uint256 thirdAmount = amount.mul(130).div(1000);
        uint256 fourthAmount = amount.mul(130).div(1000);

        balances[_receiver] = balances[_receiver].add(firstAmount);
        privateFirstWallet[_receiver] = privateFirstWallet[_receiver].add(secondAmount);
        privateSecondWallet[_receiver] = privateSecondWallet[_receiver].add(thirdAmount);
        privateIssuedSale = privateIssuedSale.add(fourthAmount);

        totalSupply = totalSupply.add(amount);
        tokenIssuedSale = tokenIssuedSale.add(amount);

        Transfer(this, _receiver, amount);
    }
    function totalTokenSupply() public constant returns (uint256) {
        return tokenIssuedSale;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public onlyTokenUnlocked returns(bool success) {
        require(balances[_from] >= _amount);
        require(approvals[_from][msg.sender] >= _amount);

        approvals[_from][msg.sender] = approvals[_from][msg.sender].sub(_amount);
        balances[_from] = balances[_from].sub(_amount);
        balances[_to] = balances[_to].add(_amount);

        emit Transfer(_from, _to, _amount);
        return true;
    }
    function maxTotalSupply() public view returns (uint256) {
        return 1000000000000000000000000000;
    }
    function endSale() external onlyManager onlySaleOpen {
        saleTime = true;
        endSaleTime = now;
        for (uint i = 1; i <= 16; i++) {
            teamVestingTimeAtSupply[i] = teamVestingTimeAtSupply[i].add(1 weeks);
        }
        for (uint j = 1; j <= 5; j++) {
            advisorVestingTimeAtSupply[j] = advisorVestingTimeAtSupply[j].add(1 weeks);
        }
    }
    function bdevIssue(address _receiver, uint256 _amount) external onlyIssuer {
        uint256 amount = _amount * 1 ether;
        require(100000000000000000000 > amount.add(tokenIssuedBdev));
        balances[_receiver] = balances[_receiver].add(amount);
        tokenIssuedBdev = tokenIssuedBdev.add(amount);
        emit Transfer(this, _receiver, amount);
    }
    function close() external onlyMaster {
        selfdestruct(msg.sender);
    }
    function maxTeamSupply() public view returns (uint256) {
        return 100000000000000000000000000;
    }
    function advisorVestingDate() view public returns(uint256) {
        return now + 3 years;
    }
    function withdrawTokens(address _to, uint256 _amount, uint256 _decimals) external onlyManager {
        if (_to == address(0)) {
            msg.sender.transfer(_amount.mul(10 ** _decimals));
        } else {
            _to.transfer(_amount.mul(10 ** _decimals));
            emit Transfer(address(0), msg.sender, _amount.mul(10 ** _decimals));
        }
    }
    function teamVestingSupplyPerTime() public view returns (uint256) {
        return 1000000000000000000000000000;
    }
    function advisorVestingTime() view public returns (uint256) {
        return 4;
    }
    function transferIssuer(address _newIssuer) public onlyMaster {
        require(_newIssuer != master);
        require(_newIssuer != issuer);
        require(_newIssuer != manager);

        issuer = _newIssuer;
        Transfer(issuer, _newIssuer);
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner].add(privateFirstWallet[_owner]).add(privateSecondWallet[_owner]);
    }
    function burnToken(uint256 _amount) external onlyManager {
        uint256 amount = _amount * 1 ether;
        require(balances[msg.sender] >= amount);

        balances[msg.sender] = balances[msg.sender].sub(amount);
        totalSupply = totalSupply.sub(amount);
        tokenIssuedSale = tokenIssuedSale.sub(amount);
        Burn(msg.sender, amount);
    }
    function reserveIssue(address _receiver, uint256 _amount) external onlyIssuer {
        uint256 amount = _amount * 1 ether;
        require((balances[_receiver].add(amount)) >= balances[_receiver]);
        balances[_receiver] += amount;
        tokenIssuedReserve = tokenIssuedReserve.add(amount);
        tokenIssuedSale = tokenIssuedSale.add(amount);
        emit Transfer(0x0, _receiver, amount);
    }
    function rndIssue(address _receiver, uint256 _tokens) external onlyIssuer {
        uint256 tokens = _tokens * 1 ether;
        require(totalSupply.add(tokens) > 100000000000000000000000000);

        balances[_receiver] = balances[_receiver].add(tokens);
        totalSupply = totalSupply.add(tokens);
        tokenIssuedRnd = tokenIssuedRnd.add(tokens);

        emit Transfer(issuer, _receiver, tokens);
    }
    function setTokenUnlock() external onlyManager onlyTokenLocked {
        require(tokenLock == true);
        tokenLock = false;
    }
    function setTokenLock() external onlyManager onlyTokenUnlocked {
        tokenLock = true;
    }
    function maxBdevSupply() public view returns (uint256) {
        return 1000000000 * 10 ** 18;
    }
    function maxRndSupply() public view returns (uint256) {
        return 100000000000000000000000000;
    }
    function maxMktSupply() public view returns (uint256) {
        return 1000000000 * 10 ** 18;
    }
    function maxAdvisorSupply() public view returns (uint256) {
        return 100000000000000000000000000;
    }
    function transfer(address _to, uint256 _amount) public onlyTokenUnlocked returns (bool success) {
        require(balances[msg.sender] >= _amount);
        balances[msg.sender] = balances[msg.sender].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        emit Transfer(msg.sender, _to, _amount);
        return true;
    }
    function advisorVestingSupplyPerTime() public view returns (uint256) {
        return 1000000000000000000000000000;
    }
    function maxSaleSupply() public view returns (uint256) {
        return 1000000000000000000000000000;
    }
    function teamVestingTime() public view returns (uint256) {
        return 10;
    }
}


// dropped 2 malformed fragment(s) from the model output
