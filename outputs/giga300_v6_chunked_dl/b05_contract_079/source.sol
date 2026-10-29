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

contract OraclizeAddrResolverI {
    function getAddress() returns (address _addr);
}

contract OraclizeI {
    address public cbAddress;
    function query(uint _timestamp, string _datasource, string _arg) payable returns (bytes32 _id);
    function query_withGasLimit(uint _timestamp, string _datasource, string _arg, uint _gaslimit) payable returns (bytes32 _id);
    function query2(uint _timestamp, string _datasource, string _arg1, string _arg2) payable returns (bytes32 _id);
    function query2_withGasLimit(uint _timestamp, string _datasource, string _arg1, string _arg2, uint _gaslimit) payable returns (bytes32 _id);
    function queryN(uint _timestamp, string _datasource, bytes _argN) payable returns (bytes32 _id);
    function queryN_withGasLimit(uint _timestamp, string _datasource, bytes _argN, uint _gaslimit) payable returns (bytes32 _id);
    function getPrice(string _datasource) returns (uint _dsprice);
    function getPrice(string _datasource, uint gaslimit) returns (uint _dsprice);
    function useCoupon(string _coupon);
    function setProofType(byte _proofType);
    function setConfig(bytes32 _config);
    function setCustomGasPrice(uint _gasPrice);
    function randomDS_getSessionPubKeyHash() returns(bytes32);
}

interface PartnerInterface{
    function payOut(address _gladiator, uint _amount) external;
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
    function ChangeAddressTrust(address _newAddress, bool _trust) public{
        require((msg.sender == m_Owner) || (trustedContracts[msg.sender] == true));
        require(_newAddress != msg.sender);

        trustedContracts[_newAddress] = _trust;
    }
}


// dropped 3 malformed fragment(s) from the model output
