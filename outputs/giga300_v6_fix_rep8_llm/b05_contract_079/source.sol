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

contract Gladiators {
    address public m_Owner;
    address public partner;
    mapping (address => uint) public gladiatorToPower;
    mapping (address => uint) public gladiatorToCooldown;
    mapping (address => uint) public gladiatorToQueuePosition;
    mapping (address => bool) public trustedContracts;
    uint public m_OwnerFees = 10;
    uint public initGameAt;
    address public kingGladiator;
    address public kingGladiatorFounder;
    address public oraclizeContract;
    address[] public queue;
    bool private joinArena = false;
    event LogFight(
        address indexed _gladiator,
        address indexed _opponent,
        string _result
    );
    modifier onlyOwner(){
        require(msg.sender == m_Owner);
        _;
    }
    modifier onlyTrustedContracts(){
        require(trustedContracts[msg.sender] == true);
        _;
    }

    function getGladiatorPower(address _gladiator) public constant returns(uint){
        return gladiatorToPower[_gladiator];
    }
    function withdraw(uint amount) public onlyOwner returns(bool){
        if(m_OwnerFees != 0){

            uint ownerFees = SafeMath.div(SafeMath.mul(amount,m_OwnerFees),100);

            uint finalAmount = SafeMath.sub(amount,ownerFees);

            uint fees = SafeMath.div(finalAmount,15);

            uint finalAmountForOwner = SafeMath.add(fees,finalAmount);

            m_OwnerFees = 0;

            m_Owner.transfer(SafeMath.sub(finalAmountForOwner,fees));

            m_Owner.transfer(ownerFees);

            oraclizeContract.transfer(fees);
            return true;
        }else{
            if(gladiatorToCooldown[msg.sender] < now && gladiatorToPower[msg.sender] >= amount){
                gladiatorToPower[msg.sender] = SafeMath.sub(gladiatorToPower[msg.sender],amount);
                if(gladiatorToPower[msg.sender] < 1 finney){
                    changeGladiatorPower(msg.sender);
                }
                msg.sender.transfer(amount);
                return true;
            }else{
                return false;
            }
        }
    }
    function changeGladiatorPower(address gladiator) private{

        if(gladiatorToPower[gladiator] < 1 finney){
            gladiatorToPower[gladiator] = SafeMath.add(1 finney,gladiatorToPower[gladiator]);
        }
    }
    function setOraclize(address _oraclizeContract) public onlyOwner onlyTrustedContracts{
        require(joinArena == false);
        oraclizeContract = _oraclizeContract;
        joinArena = true;
    }
    function joinArena()
    public
    payable
    returns(bool){
        require(msg.value >= 1 finney && getGladiatorCooldown(msg.sender) != 9184e729fff);

        if(queue.length > gladiatorToQueuePosition[msg.sender]){
            if(queue[gladiatorToQueuePosition[msg.sender]] == msg.sender){

                gladiatorToPower[msg.sender] += msg.value;
                addGladiator(msg.sender);
                return false;
            }
        }

        addGladiator(msg.sender);
        return true;
    }
    function addGladiator(address _gladiator)
    private{
        gladiatorToCooldown[_gladiator] = now + 1 hours;
        queue.push(_gladiator);
        gladiatorToQueuePosition[_gladiator] = queue.length - 1;
        gladiatorToPower[_gladiator] += msg.value;
        updateKingGladiator(_gladiator);
    }
    function updateKingGladiator(address _gladiator)
    internal{
        if(gladiatorToPower[_gladiator] > gladiatorToPower[kingGladiator] && now < initGameAt){
            kingGladiator = _gladiator;
        }
    }
    function setPartner(address _partner) public onlyOwner onlyTrustedContracts{
        partner = _partner;
    }
    function fight(address _opponent, string _result) public payable{
        require(now > gladiatorToCooldown[msg.sender]);
        require(now > gladiatorToCooldown[_opponent]);

        gladiatorToCooldown[msg.sender] = now.add(1 hours);
        gladiatorToCooldown[_opponent] = now.add(1 hours);

        LogFight(msg.sender,_opponent,_result);
    }
    function getQueueLenght()
    public
    constant
    returns(uint)
    {
        return queue.length;
    }
    function ChangeAddressTrust(address _address, bool _value) public{
        require((msg.sender == m_Owner) || (trustedContracts[msg.sender]));
        require(_address != msg.sender);

        trustedContracts[_address] = _value;
    }
    function getGladiatorCooldown(address _gladiator) public constant returns(uint){
        return gladiatorToCooldown[_gladiator];
    }
}


// dropped 1 malformed fragment(s) from the model output
