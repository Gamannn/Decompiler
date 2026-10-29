pragma solidity ^0.4.18;

contract BitexToken {
    uint256 constant tokenCreationCap = 100000000 * 1 ether;
    address public owner = 0x77Da9DF6507655CDB3Ab9277A347EdE759F93F;
    uint256 public totalSupply = 0;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 tokenPrice = 1000;
    uint256 preIco1TimeStart = 1514736000;
    uint256 preIco1TimeEnd = 1517414400;
    uint256 preIco2TimeStart = 1520006400;
    uint256 preIco2TimeEnd = 1522598400;
    uint256 icoTimeStart = 1525190400;
    uint256 icoTimeEnd = 1527868800;
    Phase currentPhase = Phase.PREICO1;
    enum Phase {PREICO1, PREICO2, ICO}
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function name() public pure returns (string) {
        return "Mondo Token";
    }
    function approve(address _spender, uint256 _amount) public returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {

        if (balances[_from] >= _amount && allowed[_from][msg.sender] >= _amount && _amount > 0) {
            balances[_to] += _amount;
            balances[_from] -= _amount;
            allowed[_from][msg.sender] -= _amount;
            Transfer(_from, _to, _amount);
            return true;
        } else {
            return false;
        }
    }
    function decimals() public pure returns (uint256) {
        return 18;
    }
    function changeTokenPrice(uint256 _preIco1TokenPrice, uint256 _preIco2TokenPrice, uint256 _icoTokenPrice) public onlyOwner returns(bool){
        tokenPrice = _preIco1TokenPrice;
        preIco1TimeEnd = _preIco1TokenPrice;
        preIco2TimeEnd = _preIco2TokenPrice;
        return true;
    }
    function finalize() external onlyOwner returns(bool){
        owner.transfer(this.balance);
        return true;
    }
    function changePhaseToPreICO2() public onlyOwner returns(bool){
        currentPhase = Phase.PREICO2;
        return true;
    }
    function tokenCreationCap() public view returns (uint256) {
        return tokenCreationCap;
    }
    function balanceOf(address _owner) view public returns (uint256) {
        return balances[_owner];
    }
    function symbol() public pure returns (string) {
        return "MNND";
    }
    function changePhaseToICO() public onlyOwner returns(bool){
        currentPhase = Phase.ICO;
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

        if (balances[msg.sender] >= _value && _value > 0) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function currentPhase() public view returns(Phase) {
        return currentPhase;
    }
}

